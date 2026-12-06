# Devirtualized pseudocode — chain bdll_1803f0753

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f0753` |
| seed | `0x63dc300d11e42565` |
| insns_emulated | `4000` |
| expected_insns | `11726` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18062533c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3604 |
| raw mem_writes | 2342 |
| stmts after lifting | 5946 |
| constant-only writes before fold | 4251 |
| constant-only writes after fold  | 4251 |
| byte-stores coalesced | 265 |
| stmts killed by DCE | 3221 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x3d56329ae50b3c95
   rcx = 0x7fff001feba0
   rdx = 0x5e536b75d2345455
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001feba0
   rip = 0x180625344
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2054), 0x0)
    t2 = concat(extract<63:8>(v2247), 0x0)
    t3 = concat(extract<63:8>(v2247), 0x1)
    t4 = (v3383 - v3145)
    t5 = (v3396 - v3421)
    t6 = (v3436 + v3428)
    t7 = (v3421 + v3145)
    t8 = (v3618 ^ v3614)
    t9 = (v3620 * v3614)
   t10 = (v3631 >> 0x3c)
   t11 = (v3640 >> 0x20)
   t12 = (v3642 >> (zext<64>(extract<7:0>(v3633)) & 0x3f))
   t13 = (v3658 ^ v3656)
   t14 = (v3660 * v3656)
   t15 = (v3671 >> 0x3c)
   t16 = (v3691 >> 0x20)
   t17 = (v3693 >> (zext<64>(extract<7:0>(v3673)) & 0x3f))
   t18 = (v3649 ^ v3627)
   t19 = (v3707 * v3614)
   t20 = (v3700 ^ v3667)
   t21 = (v3718 * v3656)
   t22 = (v3725 ^ v3714)
   t23 = (v3736 + v3729)
   t24 = (v3748 ^ v3746)
   t25 = (v3750 * v3746)
   t26 = (v3761 >> 0x3c)
   t27 = (v3770 >> 0x20)
   t28 = (v3772 >> (zext<64>(extract<7:0>(v3763)) & 0x3f))
   t29 = (v3779 ^ v3757)
   t30 = (v3786 * v3746)
   t31 = (v3793 ^ v3714)
   t32 = (v3804 ^ v3797)
   t33 = (v3815 ^ v3813)
   t34 = (v3817 * v3813)
   t35 = (v3828 >> 0x3c)
   t36 = (v3837 >> 0x20)
   t37 = (v3839 >> (zext<64>(extract<7:0>(v3830)) & 0x3f))
   t38 = (v3846 ^ v3824)
   t39 = (v3853 * v3813)
   t40 = (v3860 ^ v3714)
   t41 = (v3871 ^ v3864)
   t42 = (v3873 | v3806)
   t43 = concat(0x0, ((v3892 == 1) ? 0x1 : 0x0))
   t44 = (v3898 ^ v3896)
   t45 = (v3900 * v3896)
   t46 = (v3911 >> 0x3c)
   t47 = (v3920 >> 0x20)
   t48 = (v3922 >> (zext<64>(extract<7:0>(v3913)) & 0x3f))
   t49 = (v3929 ^ v3907)
   t50 = (v3936 * v3896)
   t51 = (v3943 ^ v3714)
   t52 = concat(0x0, ((v3969 == 1) ? 0x1 : 0x0))
   t53 = (v4020 * v3106)
   t54 = (v4028 ^ v4026)
   t55 = (v4030 * v4026)
   t56 = (v4041 >> 0x3c)
   t57 = (v4050 >> 0x20)
   t58 = (v4052 >> (zext<64>(extract<7:0>(v4043)) & 0x3f))
   t59 = zext<?>(v4066)
   t60 = (v4067 * v3738)
   t61 = (v4059 ^ v4037)
   t62 = (v4078 * v4026)
   t63 = (v4091 ^ v4089)
   t64 = (v4093 * v4089)
   t65 = (v4104 >> 0x3c)
   t66 = (v4113 >> 0x20)
   t67 = (v4115 >> (zext<64>(extract<7:0>(v4106)) & 0x3f))
   t68 = (v4122 ^ v4100)
   t69 = (v4129 * v4089)
   t70 = (v4164 - v4074)
   t71 = (v4085 ^ v4136)
   t72 = (v4185 ^ v4178)
   t73 = concat(extract<63:8>(v3947), ((v4192 == 1) ? 0x1 : 0x0))
   t74 = (v4213 ^ v4211)
   t75 = (v4215 * v4211)
   t76 = (v4226 >> 0x3c)
   t77 = (v4235 >> 0x20)
   t78 = (v4237 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
   t79 = (v4244 ^ v4222)
   t80 = (v4255 * v4211)
   t81 = (v4262 ^ v4136)
   t82 = (v4273 ^ v4266)
   t83 = concat(extract<63:8>(v4222), ((v4280 == 1) ? 0x1 : 0x0))
   t84 = (v4301 ^ v4299)
   t85 = (v4303 * v4299)
   t86 = (v4314 >> 0x3c)
   t87 = (v4323 >> 0x20)
   t88 = (v4325 >> (zext<64>(extract<7:0>(v4316)) & 0x3f))
   t89 = (v4332 ^ v4310)
   t90 = (v4339 * v4299)
   t91 = (v4346 ^ v4136)
   t92 = (v4357 ^ v4350)
   t93 = concat(0x0, ((v4364 == 1) ? 0x1 : 0x0))
   t94 = (v4022 ^ v4383)
   t95 = (v4385 * v4383)
   t96 = (v4396 >> 0x3c)
   t97 = (v4405 >> 0x20)
   t98 = (v4407 >> (zext<64>(extract<7:0>(v4398)) & 0x3f))
   t99 = (v4414 ^ v4392)
  t100 = (v4425 * v4383)
  t101 = (v4432 ^ v4136)
  t102 = (v4174 + v4074)
  t103 = (v4462 - v4454)
  t104 = (v4472 + v4464)
  t105 = zext<?>(v4482)
  t106 = concat(extract<63:8>(v4483), (((v4280 == 1) ? 0x1 : 0x0) & ((v4192 == 1) ? 0x1 : 0x0)))
  t107 = concat(extract<63:8>(v4483), ((((v4280 == 1) ? 0x1 : 0x0) & ((v4192 == 1) ? 0x1 : 0x0)) & ((v4364 == 1) ? 0x1 : 0x0)))
  t108 = zext<?>(v4500)
  t109 = zext<?>(v4503)
  t110 = (v4474 * v4504)
  t111 = (v4522 + v4454)
  t112 = (v4651 - v4568)
  t113 = concat(extract<63:8>(v4074), 0x0)
  t114 = (v4975 - v4568)
  t115 = (v4977 - v4674)
  t116 = (v4997 ^ v4993)
  t117 = (v4999 * v4993)
  t118 = (v5010 >> 0x3c)
  t119 = (v5019 >> 0x20)
  t120 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
  t121 = (v5035 + v4985)
  t122 = (v5028 ^ v5006)
  t123 = (v5045 * v4993)
  t124 = (v5058 ^ v5056)
  t125 = (v5060 * v5056)
  t126 = (v5071 >> 0x3c)
  t127 = (v5080 >> 0x20)
  t128 = (v5082 >> (zext<64>(extract<7:0>(v5073)) & 0x3f))
  t129 = (v5089 ^ v5067)
  t130 = (v5096 * v5056)
  t131 = (v5142 + v4568)
  t132 = (v5152 - v5144)
  t133 = (v5103 ^ v5052)
  t134 = (v5202 ^ v5200)
  t135 = (v5204 * v5200)
  t136 = (v5215 >> 0x3c)
  t137 = (v5224 >> 0x20)
  t138 = (v5226 >> (zext<64>(extract<7:0>(v5217)) & 0x3f))
  t139 = (v5233 ^ v5211)
  t140 = (v5240 * v5200)
  t141 = (v5247 ^ v5052)
  t142 = concat(extract<63:8>(v4074), ((v5266 == 1) ? 0x1 : 0x0))
  t143 = (v5276 ^ v5274)
  t144 = (v5278 * v5274)
  t145 = (v5289 >> 0x3c)
  t146 = (v5298 >> 0x20)
  t147 = (v5300 >> (zext<64>(extract<7:0>(v5291)) & 0x3f))
  t148 = (v5307 ^ v5285)
  t149 = (v5314 * v5274)
  t150 = (v5321 ^ v5052)
  t151 = concat(0x0, ((v5340 == 1) ? 0x1 : 0x0))
  t152 = (v5350 ^ v5348)
  t153 = (v5352 * v5348)
  t154 = (v5363 >> 0x3c)
  t155 = (v5372 >> 0x20)
  t156 = (v5374 >> (zext<64>(extract<7:0>(v5365)) & 0x3f))
  t157 = (v5381 ^ v5359)
  t158 = (v5388 * v5348)
  t159 = (v5395 ^ v5052)
  t160 = (v5399 - v4568)
  t161 = (v5406 - v4674)
  t162 = (v5438 + v5430)
  t163 = (v5144 + v3028)
  t164 = concat(extract<63:8>(v4074), (((v5266 == 1) ? 0x1 : 0x0) & ((v5194 == 1) ? 0x1 : 0x0)))
  t165 = concat(extract<63:8>(v4074), ((((v5266 == 1) ? 0x1 : 0x0) & ((v5194 == 1) ? 0x1 : 0x0)) & ((v5340 == 1) ? 0x1 : 0x0)))
  t166 = zext<?>(v5479)
  t167 = (v5512 | v4275)
  t168 = (v4995 - v5527)
  t169 = concat(extract<63:8>(v5430), 0x0)
  t170 = (v5514 | v4187)
  t171 = concat(0xae524ea9bbbd46, ((v5551 == 0) ? 0x1 : 0x0))
  t172 = concat(0xae524ea9bbbd46, (((v5551 == 0) ? 0x1 : 0x0) & 0x7c))
  t173 = zext<?>(v5616)
  t174 = (v5619 | v5597)
  t175 = (v5529 * v5626)
  t176 = (v5644 + v5527)
  t177 = concat(0x0, (((v4364 == 1) ? 0x1 : 0x0) & ((v4280 == 1) ? 0x1 : 0x0)))
  t178 = concat(0x0, ((((v4364 == 1) ? 0x1 : 0x0) & ((v4280 == 1) ? 0x1 : 0x0)) & ((v4192 == 1) ? 0x1 : 0x0)))
  t179 = zext<?>(v5693)
  t180 = zext<?>(v5698)
  t181 = zext<?>(v5713)
  t182 = zext<?>(v6042)
  t183 = concat(extract<63:8>(v6043), 0x0)
  t184 = concat(0xabb69cf47a6ce3, ((v5340 == 1) ? 0x1 : 0x0))
  t185 = concat(0xabb69cf47a6ce3, (((v5340 == 1) ? 0x1 : 0x0) & ((v5266 == 1) ? 0x1 : 0x0)))
  t186 = concat(0xabb69cf47a6ce3, ((((v5340 == 1) ? 0x1 : 0x0) & ((v5266 == 1) ? 0x1 : 0x0)) & ((v5194 == 1) ? 0x1 : 0x0)))
  t187 = zext<?>(v8432)
  t188 = zext<?>(v8437)
  t189 = (v8533 ^ v8541)
  t190 = (v8543 - v8550)
  t191 = (v8585 | v4504)
  t192 = (v8594 * v8598)
  t193 = (v8604 * v8600)
  t194 = (v8610 * v8600)
  t195 = (v8606 + v8598)
  t196 = (v8624 * v8598)
  t197 = (v8626 + v8612)
  t198 = (v8616 + v8640)
  t199 = (v8640 + v8598)
  t200 = (v8612 + v8683)
  t201 = (v8691 - v8654)
  t202 = (v8732 - v8734)
  t203 = (v8767 * v8673)
  t204 = (v8777 * v8773)
  t205 = (v8779 + v8673)
  t206 = (v8803 * v8773)
  t207 = (v8797 + v8810)
  t208 = (v8791 + v8822)
  t209 = (v8810 - v8822)
  t210 = (v8865 - v8867)
  t211 = (v8869 * v5626)
  t212 = (v8877 + v8867)
  t213 = (v8900 - v8902)
  t214 = (v8912 | v8769)
  t215 = (v8914 * v8904)
  t216 = (v8938 - v8934)
  t217 = (v8958 + v8902)
  t218 = (v21947 + v21945)
  t219 = (v21949 + 0x63e19)
  t220 = (v23056 + v4436)
  t221 = (v23058 * v4504)
  t222 = (v23084 + v23066)
  t223 = (v23111 * v23113)
  t224 = (v23121 * v23113)
  t225 = (v21945 + v23129)
  t226 = (v23129 - v23141)
  t227 = (v23155 + v23153)
  t228 = (v23115 + v23070)
  t229 = (v23169 + v23141)
  t230 = (v23193 + v23185)
  t231 = (v23195 + v21957)
  t232 = (v23379 * v23377)
  t233 = (v23381 + v23385)
  t234 = (v23395 - v23368)
  t235 = (v23405 + v23397)
  t236 = (v23417 * v23348)
  t237 = (v23368 + v23419)
  t238 = extract<63:56>(v2059)
  t239 = extract<55:48>(v2059)
  t240 = extract<47:40>(v2059)
  t241 = extract<39:32>(v2059)
  t242 = extract<31:24>(v2059)
  t243 = extract<23:16>(v2059)
  t244 = extract<15:8>(v2059)
  t245 = extract<63:56>(v2050)
  t246 = extract<55:48>(v2050)
  t247 = extract<47:40>(v2050)
  t248 = extract<39:32>(v2050)
  t249 = extract<31:24>(v2050)
  t250 = extract<23:16>(v2050)
  t251 = extract<15:8>(v2050)
  t252 = extract<63:56>(v2056)
  t253 = extract<55:48>(v2056)
  t254 = extract<47:40>(v2056)
  t255 = extract<39:32>(v2056)
  t256 = extract<31:24>(v2056)
  t257 = extract<23:16>(v2056)
  t258 = extract<15:8>(v2056)
  t259 = extract<63:56>(v2048)
  t260 = extract<55:48>(v2048)
  t261 = extract<47:40>(v2048)
  t262 = extract<39:32>(v2048)
  t263 = extract<31:24>(v2048)
  t264 = extract<23:16>(v2048)
  t265 = extract<15:8>(v2048)
  t266 = extract<63:56>(v2049)
  t267 = extract<55:48>(v2049)
  t268 = extract<47:40>(v2049)
  t269 = extract<39:32>(v2049)
  t270 = extract<31:24>(v2049)
  t271 = extract<23:16>(v2049)
  t272 = extract<15:8>(v2049)
  t273 = extract<63:56>(v2055)
  t274 = extract<55:48>(v2055)
  t275 = extract<47:40>(v2055)
  t276 = extract<39:32>(v2055)
  t277 = extract<31:24>(v2055)
  t278 = extract<23:16>(v2055)
  t279 = extract<15:8>(v2055)
  t280 = extract<63:56>(v2054)
  t281 = extract<55:48>(v2054)
  t282 = extract<47:40>(v2054)
  t283 = extract<39:32>(v2054)
  t284 = extract<31:24>(v2054)
  t285 = extract<23:16>(v2054)
  t286 = extract<15:8>(v2054)
  t287 = extract<63:56>(v2051)
  t288 = extract<55:48>(v2051)
  t289 = extract<47:40>(v2051)
  t290 = extract<39:32>(v2051)
  t291 = extract<31:24>(v2051)
  t292 = extract<23:16>(v2051)
  t293 = extract<15:8>(v2051)
  t294 = extract<63:56>(v2247)
  t295 = extract<55:48>(v2247)
  t296 = extract<47:40>(v2247)
  t297 = extract<39:32>(v2247)
  t298 = extract<31:24>(v2247)
  t299 = extract<23:16>(v2247)
  t300 = extract<15:8>(v2247)
  t301 = extract<63:56>(v2058)
  t302 = extract<55:48>(v2058)
  t303 = extract<47:40>(v2058)
  t304 = extract<39:32>(v2058)
  t305 = extract<31:24>(v2058)
  t306 = extract<23:16>(v2058)
  t307 = extract<15:8>(v2058)
  t308 = extract<63:56>(v2053)
  t309 = extract<55:48>(v2053)
  t310 = extract<47:40>(v2053)
  t311 = extract<39:32>(v2053)
  t312 = extract<31:24>(v2053)
  t313 = extract<23:16>(v2053)
  t314 = extract<15:8>(v2053)
  t315 = extract<63:56>(v2057)
  t316 = extract<55:48>(v2057)
  t317 = extract<47:40>(v2057)
  t318 = extract<39:32>(v2057)
  t319 = extract<31:24>(v2057)
  t320 = extract<23:16>(v2057)
  t321 = extract<15:8>(v2057)
  t322 = extract<63:56>(v3041)
  t323 = extract<55:48>(v3041)
  t324 = extract<47:40>(v3041)
  t325 = extract<39:32>(v3041)
  t326 = extract<31:24>(v3041)
  t327 = extract<23:16>(v3041)
  t328 = extract<15:8>(v3041)
  t329 = extract<63:56>(v3080)
  t330 = extract<55:48>(v3080)
  t331 = extract<47:40>(v3080)
  t332 = extract<39:32>(v3080)
  t333 = extract<31:24>(v3080)
  t334 = extract<23:16>(v3080)
  t335 = extract<15:8>(v3080)
  t336 = extract<63:56>(v3106)
  t337 = extract<55:48>(v3106)
  t338 = extract<47:40>(v3106)
  t339 = extract<39:32>(v3106)
  t340 = extract<31:24>(v3106)
  t341 = extract<23:16>(v3106)
  t342 = extract<15:8>(v3106)
  t343 = extract<63:56>(v3119)
  t344 = extract<55:48>(v3119)
  t345 = extract<47:40>(v3119)
  t346 = extract<39:32>(v3119)
  t347 = extract<31:24>(v3119)
  t348 = extract<23:16>(v3119)
  t349 = extract<15:8>(v3119)
  t350 = extract<63:56>(v3132)
  t351 = extract<55:48>(v3132)
  t352 = extract<47:40>(v3132)
  t353 = extract<39:32>(v3132)
  t354 = extract<31:24>(v3132)
  t355 = extract<23:16>(v3132)
  t356 = extract<15:8>(v3132)
  t357 = extract<63:56>(v3145)
  t358 = extract<55:48>(v3145)
  t359 = extract<47:40>(v3145)
  t360 = extract<39:32>(v3145)
  t361 = extract<31:24>(v3145)
  t362 = extract<23:16>(v3145)
  t363 = extract<15:8>(v3145)
  t364 = (v3947 - v3954)
  t365 = (extract<31:0>(v4016) & extract<31:0>(v3894))
  t366 = extract<63:56>(v4187)
  t367 = extract<55:48>(v4187)
  t368 = extract<47:40>(v4187)
  t369 = extract<39:32>(v4187)
  t370 = extract<31:24>(v4187)
  t371 = extract<23:16>(v4187)
  t372 = extract<15:8>(v4187)
  t373 = extract<63:56>(v4275)
  t374 = extract<55:48>(v4275)
  t375 = extract<47:40>(v4275)
  t376 = extract<39:32>(v4275)
  t377 = extract<31:24>(v4275)
  t378 = extract<23:16>(v4275)
  t379 = extract<15:8>(v4275)
  t380 = extract<63:56>(v4359)
  t381 = extract<55:48>(v4359)
  t382 = extract<47:40>(v4359)
  t383 = extract<39:32>(v4359)
  t384 = extract<31:24>(v4359)
  t385 = extract<23:16>(v4359)
  t386 = extract<15:8>(v4359)
  t387 = extract<63:56>(v4436)
  t388 = extract<55:48>(v4436)
  t389 = extract<47:40>(v4436)
  t390 = extract<39:32>(v4436)
  t391 = extract<31:24>(v4436)
  t392 = extract<23:16>(v4436)
  t393 = extract<15:8>(v4436)
  t394 = extract<31:0>(v4293)
  t395 = ((((v4280 == 1) ? 0x1 : 0x0) & ((v4192 == 1) ? 0x1 : 0x0)) & ((v4364 == 1) ? 0x1 : 0x0))
  t396 = zext<?>(v4499)
  t397 = (v4500 & 0x1)
  t398 = extract<63:56>(v4504)
  t399 = extract<55:48>(v4504)
  t400 = extract<47:40>(v4504)
  t401 = extract<39:32>(v4504)
  t402 = extract<31:24>(v4503)
  t403 = extract<23:16>(v4503)
  t404 = extract<15:8>(v4503)
  t405 = (v5179 - v5186)
  t406 = (v5251 - v5258)
  t407 = (v5325 - v5332)
  t408 = ((((v5266 == 1) ? 0x1 : 0x0) & ((v5194 == 1) ? 0x1 : 0x0)) & ((v5340 == 1) ? 0x1 : 0x0))
  t409 = zext<?>(v5478)
  t410 = extract<63:56>(v5493)
  t411 = extract<55:48>(v5493)
  t412 = extract<47:40>(v5493)
  t413 = extract<39:32>(v5493)
  t414 = extract<31:24>(v5493)
  t415 = extract<23:16>(v5493)
  t416 = extract<15:8>(v5493)
  t417 = (((v5551 == 0) ? 0x1 : 0x0) & 0x7c)
  t418 = zext<?>(v5615)
  t419 = extract<63:56>(v5626)
  t420 = extract<55:48>(v5626)
  t421 = extract<47:40>(v5626)
  t422 = extract<39:32>(v5626)
  t423 = extract<31:24>(v5626)
  t424 = extract<23:16>(v5626)
  t425 = extract<15:8>(v5626)
  t426 = extract<63:56>(v5648)
  t427 = extract<55:48>(v5648)
  t428 = extract<47:40>(v5648)
  t429 = extract<39:32>(v5648)
  t430 = extract<31:24>(v5648)
  t431 = extract<23:16>(v5648)
  t432 = extract<15:8>(v5648)
  t433 = ((((v4364 == 1) ? 0x1 : 0x0) & ((v4280 == 1) ? 0x1 : 0x0)) & ((v4192 == 1) ? 0x1 : 0x0))
  t434 = zext<?>(v5692)
  t435 = (v5693 & 0x1)
  t436 = (0x1 | v5698)
  t437 = extract<63:56>(v5714)
  t438 = extract<55:48>(v5714)
  t439 = extract<47:40>(v5714)
  t440 = extract<39:32>(v5714)
  t441 = extract<31:24>(v5713)
  t442 = extract<23:16>(v5713)
  t443 = extract<15:8>(v5713)
  t444 = extract<31:0>(v6023)
  t445 = ((((v5340 == 1) ? 0x1 : 0x0) & ((v5266 == 1) ? 0x1 : 0x0)) & ((v5194 == 1) ? 0x1 : 0x0))
  t446 = zext<?>(v8431)
  t447 = (v8432 | 0x3989e083)
  t448 = extract<63:56>(v8566)
  t449 = extract<55:48>(v8566)
  t450 = extract<47:40>(v8566)
  t451 = extract<39:32>(v8566)
  t452 = extract<31:24>(v8566)
  t453 = extract<23:16>(v8566)
  t454 = extract<15:8>(v8566)
  t455 = extract<63:56>(v8711)
  t456 = extract<55:48>(v8711)
  t457 = extract<47:40>(v8711)
  t458 = extract<39:32>(v8711)
  t459 = extract<31:24>(v8711)
  t460 = extract<23:16>(v8711)
  t461 = extract<15:8>(v8711)
  t462 = extract<63:56>(v8748)
  t463 = extract<55:48>(v8748)
  t464 = extract<47:40>(v8748)
  t465 = extract<39:32>(v8748)
  t466 = extract<31:24>(v8748)
  t467 = extract<23:16>(v8748)
  t468 = extract<15:8>(v8748)
  t469 = extract<63:56>(v8846)
  t470 = extract<55:48>(v8846)
  t471 = extract<47:40>(v8846)
  t472 = extract<39:32>(v8846)
  t473 = extract<31:24>(v8846)
  t474 = extract<23:16>(v8846)
  t475 = extract<15:8>(v8846)
  t476 = extract<63:56>(v8881)
  t477 = extract<55:48>(v8881)
  t478 = extract<47:40>(v8881)
  t479 = extract<39:32>(v8881)
  t480 = extract<31:24>(v8881)
  t481 = extract<23:16>(v8881)
  t482 = extract<15:8>(v8881)
  t483 = extract<63:56>(v8769)
  t484 = extract<55:48>(v8769)
  t485 = extract<47:40>(v8769)
  t486 = extract<39:32>(v8769)
  t487 = extract<31:24>(v8769)
  t488 = extract<23:16>(v8769)
  t489 = extract<15:8>(v8769)
  t490 = extract<63:56>(v8966)
  t491 = extract<55:48>(v8966)
  t492 = extract<47:40>(v8966)
  t493 = extract<39:32>(v8966)
  t494 = extract<31:24>(v8966)
  t495 = extract<23:16>(v8966)
  t496 = extract<15:8>(v8966)
  t497 = extract<63:56>(v21957)
  t498 = extract<55:48>(v21957)
  t499 = extract<47:40>(v21957)
  t500 = extract<39:32>(v21957)
  t501 = extract<31:24>(v21957)
  t502 = extract<23:16>(v21957)
  t503 = extract<15:8>(v21957)
  t504 = extract<63:56>(v21989)
  t505 = extract<55:48>(v21989)
  t506 = extract<47:40>(v21989)
  t507 = extract<39:32>(v21989)
  t508 = extract<31:24>(v21989)
  t509 = extract<23:16>(v21989)
  t510 = extract<15:8>(v21989)
  t511 = extract<63:56>(v22028)
  t512 = extract<55:48>(v22028)
  t513 = extract<47:40>(v22028)
  t514 = extract<39:32>(v22028)
  t515 = extract<31:24>(v22028)
  t516 = extract<23:16>(v22028)
  t517 = extract<15:8>(v22028)
  t518 = extract<63:56>(v22041)
  t519 = extract<55:48>(v22041)
  t520 = extract<47:40>(v22041)
  t521 = extract<39:32>(v22041)
  t522 = extract<31:24>(v22041)
  t523 = extract<23:16>(v22041)
  t524 = extract<15:8>(v22041)
  t525 = extract<63:56>(v22054)
  t526 = extract<55:48>(v22054)
  t527 = extract<47:40>(v22054)
  t528 = extract<39:32>(v22054)
  t529 = extract<31:24>(v22054)
  t530 = extract<23:16>(v22054)
  t531 = extract<15:8>(v22054)
  t532 = extract<63:56>(v22067)
  t533 = extract<55:48>(v22067)
  t534 = extract<47:40>(v22067)
  t535 = extract<39:32>(v22067)
  t536 = extract<31:24>(v22067)
  t537 = extract<23:16>(v22067)
  t538 = extract<15:8>(v22067)
  t539 = extract<63:56>(v22080)
  t540 = extract<55:48>(v22080)
  t541 = extract<47:40>(v22080)
  t542 = extract<39:32>(v22080)
  t543 = extract<31:24>(v22080)
  t544 = extract<23:16>(v22080)
  t545 = extract<15:8>(v22080)
  t546 = extract<63:56>(v22093)
  t547 = extract<55:48>(v22093)
  t548 = extract<47:40>(v22093)
  t549 = extract<39:32>(v22093)
  t550 = extract<31:24>(v22093)
  t551 = extract<23:16>(v22093)
  t552 = extract<15:8>(v22093)
  t553 = extract<63:56>(v23092)
  t554 = extract<55:48>(v23092)
  t555 = extract<47:40>(v23092)
  t556 = extract<39:32>(v23092)
  t557 = extract<31:24>(v23092)
  t558 = extract<23:16>(v23092)
  t559 = extract<15:8>(v23092)
  t560 = extract<63:56>(v23221)
  t561 = extract<55:48>(v23221)
  t562 = extract<47:40>(v23221)
  t563 = extract<39:32>(v23221)
  t564 = extract<31:24>(v23221)
  t565 = extract<23:16>(v23221)
  t566 = extract<15:8>(v23221)
  t567 = extract<63:56>(v23471)
  t568 = extract<55:48>(v23471)
  t569 = extract<47:40>(v23471)
  t570 = extract<39:32>(v23471)
  t571 = extract<31:24>(v23471)
  t572 = extract<23:16>(v23471)
  t573 = extract<15:8>(v23471)
  t574 = extract<63:56>(v23484)
  t575 = extract<55:48>(v23484)
  t576 = extract<47:40>(v23484)
  t577 = extract<39:32>(v23484)
  t578 = extract<31:24>(v23484)
  t579 = extract<23:16>(v23484)
  t580 = extract<15:8>(v23484)
  t581 = extract<63:56>(v23523)
  t582 = extract<55:48>(v23523)
  t583 = extract<47:40>(v23523)
  t584 = extract<39:32>(v23523)
  t585 = extract<31:24>(v23523)
  t586 = extract<23:16>(v23523)
  t587 = extract<15:8>(v23523)
  t588 = extract<63:56>(v23549)
  t589 = extract<55:48>(v23549)
  t590 = extract<47:40>(v23549)
  t591 = extract<39:32>(v23549)
  t592 = extract<31:24>(v23549)
  t593 = extract<23:16>(v23549)
  t594 = extract<15:8>(v23549)
  t595 = extract<63:56>(v23562)
  t596 = extract<55:48>(v23562)
  t597 = extract<47:40>(v23562)
  t598 = extract<39:32>(v23562)
  t599 = extract<31:24>(v23562)
  t600 = extract<23:16>(v23562)
  t601 = extract<15:8>(v23562)
  t602 = extract<63:56>(v23575)
  t603 = extract<55:48>(v23575)
  t604 = extract<47:40>(v23575)
  t605 = extract<39:32>(v23575)
  t606 = extract<31:24>(v23575)
  t607 = extract<23:16>(v23575)
  t608 = extract<15:8>(v23575)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801bbfed: mov rax, qword ptr [r12]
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
    r14 = t1;

    // 0x180625412: mov r13, r9
    r13 = v3411;

    // 0x180625426: sub r10, r8
    r10 = t5;

    // 0x180625433: add r11, r10
    r11 = t6;

    // 0x18062543a: add r8, rbx
    r8 = t7;

    // 0x18062543d: add r8, r11
    r8 = v3450;

    // 0x180625457: mov r10, rcx
    r10 = v3486;

    // 0x180625475: add rbx, r11
    rbx = v3518;

    // 0x1806254a3: add r11, r10
    r11 = v3587;

    // 0x1806254b7: mov rax, qword ptr [rbp - 0x148]
    rax = v3132;

    // 0x1806254be: mov r11, rax
    r11 = v3616;

    // 0x1806254c1: xor r11, r10
    r11 = t8;

    // 0x1806254c4: imul r11, r10
    r11 = t9;

    // 0x1806254c8: mov rcx, r11
    rcx = v3627;

    // 0x1806254cb: shr rcx, 0x3c
    rcx = t10;

    // 0x1806254cf: mov r9, r11
    r9 = v3627;

    // 0x1806254d2: shr r9, 0x20
    r9 = t11;

    // 0x1806254d6: shr r9, cl
    r9 = t12;

    // 0x1806254e3: mov r14, rax
    r14 = v3616;

    // 0x1806254e6: xor r14, rbx
    r14 = t13;

    // 0x1806254e9: imul r14, rbx
    r14 = t14;

    // 0x1806254ed: mov rcx, r14
    rcx = v3667;

    // 0x1806254f0: shr rcx, 0x3c
    rcx = t15;

    // 0x1806254fb: mov r12, r14
    r12 = v3667;

    // 0x1806254fe: shr r12, 0x20
    r12 = t16;

    // 0x180625502: shr r12, cl
    r12 = t17;

    // 0x180625505: xor r9, r11
    r9 = t18;

    // 0x180625508: imul r9, r10
    r9 = t19;

    // 0x18062550c: xor r12, r14
    r12 = t20;

    // 0x18062550f: imul r12, rbx
    r12 = t21;

    // 0x180625513: xor r12, r9
    r12 = t22;

    // 0x180625520: add r10, r12
    r10 = t23;

    // 0x18062552d: mov rbx, rax
    rbx = v3616;

    // 0x180625530: xor rbx, r11
    rbx = t24;

    // 0x180625533: imul rbx, r11
    rbx = t25;

    // 0x180625537: mov rcx, rbx
    rcx = v3757;

    // 0x18062553a: shr rcx, 0x3c
    rcx = t26;

    // 0x18062553e: mov r14, rbx
    r14 = v3757;

    // 0x180625541: shr r14, 0x20
    r14 = t27;

    // 0x180625545: shr r14, cl
    r14 = t28;

    // 0x180625548: xor r14, rbx
    r14 = t29;

    // 0x18062554b: imul r14, r11
    r14 = t30;

    // 0x18062554f: xor r14, r9
    r14 = t31;

    // 0x18062555c: xor r11, r14
    r11 = t32;

    // 0x180625569: mov r14, rax
    r14 = v3616;

    // 0x18062556c: xor r14, rbx
    r14 = t33;

    // 0x18062556f: imul r14, rbx
    r14 = t34;

    // 0x180625573: mov rcx, r14
    rcx = v3824;

    // 0x180625576: shr rcx, 0x3c
    rcx = t35;

    // 0x18062557a: mov r12, r14
    r12 = v3824;

    // 0x18062557d: shr r12, 0x20
    r12 = t36;

    // 0x180625581: shr r12, cl
    r12 = t37;

    // 0x180625584: xor r12, r14
    r12 = t38;

    // 0x180625587: imul r12, rbx
    r12 = t39;

    // 0x18062558b: xor r12, r9
    r12 = t40;

    // 0x180625598: xor rcx, r12
    rcx = t41;

    // 0x18062559d: or rcx, r11
    rcx = t42;

    // 0x1806255a0: sete bl
    rbx = t43;

    // 0x1806255ad: mov r14, rax
    r14 = v3616;

    // 0x1806255b0: xor r14, r11
    r14 = t44;

    // 0x1806255b3: imul r14, r11
    r14 = t45;

    // 0x1806255b7: mov rcx, r14
    rcx = v3907;

    // 0x1806255ba: shr rcx, 0x3c
    rcx = t46;

    // 0x1806255be: mov r12, r14
    r12 = v3907;

    // 0x1806255c1: shr r12, 0x20
    r12 = t47;

    // 0x1806255c5: shr r12, cl
    r12 = t48;

    // 0x1806255c8: xor r12, r14
    r12 = t49;

    // 0x1806255cb: imul r12, r11
    r12 = t50;

    // 0x1806255cf: xor r12, r9
    r12 = t51;

    // 0x1806255ec: mov rax, qword ptr [rcx + rdx]
    rax = v3020;

    // 0x1806255fe: mov rax, qword ptr [rcx + rsi]
    rax = v3020;

    // 0x180625613: mov rcx, qword ptr [rcx + rdi]
    rcx = v3020;

    // 0x18062561e: sete r14b
    r14 = t52;

    // 0x180625630: imul rdi, qword ptr [rbp - 0x30]
    rdi = t53;

    // 0x18062563f: mov rsi, rdi
    rsi = v4022;

    // 0x180625642: xor rsi, rdx
    rsi = t54;

    // 0x180625645: imul rsi, rdx
    rsi = t55;

    // 0x180625649: mov rcx, rsi
    rcx = v4037;

    // 0x18062564c: shr rcx, 0x3c
    rcx = t56;

    // 0x180625650: mov r9, rsi
    r9 = v4037;

    // 0x180625653: shr r9, 0x20
    r9 = t57;

    // 0x180625657: shr r9, cl
    r9 = t58;

    // 0x18062565a: and r14d, ebx
    r14 = t59;

    // 0x18062565d: imul r14, r10
    r14 = t60;

    // 0x180625661: xor r9, rsi
    r9 = t61;

    // 0x180625664: imul r9, rdx
    r9 = t62;

    // 0x180625672: mov r10, rdi
    r10 = v4022;

    // 0x180625675: xor r10, rdx
    r10 = t63;

    // 0x180625678: imul r10, rdx
    r10 = t64;

    // 0x18062567c: mov rcx, r10
    rcx = v4100;

    // 0x18062567f: shr rcx, 0x3c
    rcx = t65;

    // 0x180625683: mov rsi, r10
    rsi = v4100;

    // 0x180625686: shr rsi, 0x20
    rsi = t66;

    // 0x18062568a: shr rsi, cl
    rsi = t67;

    // 0x18062568d: xor rsi, r10
    rsi = t68;

    // 0x180625690: imul rsi, rdx
    rsi = t69;

    // 0x180625694: mov r15, qword ptr [rbp - 0x158]
    r15 = v2932;

    // 0x18062569e: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2824;

    // 0x1806256b8: sub rdx, r14
    rdx = t70;

    // 0x1806256bb: imul rdx, rax
    rdx = v4166;

    // 0x1806256bf: xor r9, rsi
    r9 = t71;

    // 0x1806256cc: xor rax, r9
    rax = t72;

    // 0x1806256d6: sete r12b
    r12 = t73;

    // 0x1806256e8: mov r10, rdi
    r10 = v4022;

    // 0x1806256eb: xor r10, r9
    r10 = t74;

    // 0x1806256ee: imul r10, r9
    r10 = t75;

    // 0x1806256f2: mov rcx, r10
    rcx = v4222;

    // 0x1806256f5: shr rcx, 0x3c
    rcx = t76;

    // 0x1806256f9: mov r11, r10
    r11 = v4222;

    // 0x1806256fc: shr r11, 0x20
    r11 = t77;

    // 0x180625700: shr r11, cl
    r11 = t78;

    // 0x180625703: mov rax, qword ptr [rbp - 0x10]
    rax = v3145;

    // 0x180625707: movdqu xmm0, xmmword ptr [r13 + rax]
    zmm0 = 0x0;

    // 0x18062570e: xor r11, r10
    r11 = t79;

    // 0x180625711: imul r11, r9
    r11 = t80;

    // 0x180625715: xor r11, rsi
    r11 = t81;

    // 0x180625722: xor rax, r11
    rax = t82;

    // 0x18062572c: sete r10b
    r10 = t83;

    // 0x18062573e: mov r9, rdi
    r9 = v4022;

    // 0x180625741: xor r9, rax
    r9 = t84;

    // 0x180625744: imul r9, rax
    r9 = t85;

    // 0x180625748: mov rcx, r9
    rcx = v4310;

    // 0x18062574b: shr rcx, 0x3c
    rcx = t86;

    // 0x18062574f: mov r11, r9
    r11 = v4310;

    // 0x180625752: shr r11, 0x20
    r11 = t87;

    // 0x180625756: shr r11, cl
    r11 = t88;

    // 0x180625759: xor r11, r9
    r11 = t89;

    // 0x18062575c: imul r11, rax
    r11 = t90;

    // 0x180625760: xor r11, rsi
    r11 = t91;

    // 0x18062576d: xor rax, r11
    rax = t92;

    // 0x180625774: sete r13b
    r13 = t93;

    // 0x180625786: xor rdi, rax
    rdi = t94;

    // 0x180625789: imul rdi, rax
    rdi = t95;

    // 0x18062578d: mov rcx, rdi
    rcx = v4392;

    // 0x180625790: shr rcx, 0x3c
    rcx = t96;

    // 0x180625794: mov r9, rdi
    r9 = v4392;

    // 0x180625797: shr r9, 0x20
    r9 = t97;

    // 0x18062579b: shr r9, cl
    r9 = t98;

    // 0x1806257ac: xor r9, rdi
    r9 = t99;

    // 0x1806257af: imul r9, rax
    r9 = t100;

    // 0x1806257b3: xor r9, rsi
    r9 = t101;

    // 0x1806257bd: add rdx, r14
    rdx = t102;

    // 0x1806257c0: mov rax, r9
    rax = v4436;

    // 0x1806257c3: sub rax, rdx
    rax = t103;

    // 0x1806257d0: add r11, rax
    r11 = t104;

    // 0x1806257d3: mov eax, r10d
    rax = t105;

    // 0x1806257d6: and al, r12b
    rax = t106;

    // 0x1806257d9: and al, r13b
    rax = t107;

    // 0x1806257dc: movzx eax, al
    rax = t108;

    // 0x1806257df: and eax, ebx
    rax = t109;

    // 0x1806257e8: imul r11, rax
    r11 = t110;

    // 0x1806257f6: mov rdi, rcx
    rdi = v4423;

    // 0x1806257f9: mov r8, rcx
    r8 = v4423;

    // 0x1806257fc: xor r8, rax
    r8 = v4526;

    // 0x180625803: mov rcx, r8
    rcx = v4539;

    // 0x18062580a: mov rsi, r8
    rsi = v4539;

    // 0x180625814: add r11, rdx
    r11 = t111;

    // 0x180625828: mov r8, rdi
    r8 = v4528;

    // 0x18062582b: mov r9, rdi
    r9 = v4528;

    // 0x18062582e: xor r8, rdx
    r8 = v4587;

    // 0x180625835: mov rcx, r8
    rcx = v4600;

    // 0x18062583c: mov rax, r8
    rax = v4600;

    // 0x180625863: sub r12, r11
    r12 = t112;

    // 0x180625870: imul r12, rcx
    r12 = v4653;

    // 0x180625889: mov r10, rdx
    r10 = v4702;

    // 0x18062589d: mov r8, r9
    r8 = v4591;

    // 0x1806258a0: mov rsi, r9
    rsi = v4591;

    // 0x1806258a3: xor rsi, rdx
    rsi = v4717;

    // 0x1806258aa: mov rcx, rsi
    rcx = v4730;

    // 0x1806258b1: mov r9, rsi
    r9 = v4730;

    // 0x1806258d2: sete r14b
    r14 = t113;

    // 0x1806258e4: mov r9, r8
    r9 = v4719;

    // 0x1806258eb: xor r9, rdx
    r9 = v4793;

    // 0x1806258f2: mov rcx, r9
    rcx = v4815;

    // 0x1806258f9: mov rsi, r9
    rsi = v4815;

    // 0x18062593b: mov rsi, r8
    rsi = v4719;

    // 0x18062593e: xor rsi, rdx
    rsi = v4906;

    // 0x180625945: mov rcx, rsi
    rcx = v4917;

    // 0x18062594c: mov rdi, rsi
    rdi = v4917;

    // 0x180625967: mov rax, rdi
    rax = v4957;

    // 0x18062596a: sub rax, r11
    rax = t114;

    // 0x18062596d: sub rax, r12
    rax = t115;

    // 0x18062597a: mov r10, qword ptr [rbp - 0x188]
    r10 = v3041;

    // 0x180625981: mov rdx, r10
    rdx = v4995;

    // 0x180625984: xor rdx, r8
    rdx = t116;

    // 0x180625987: imul rdx, r8
    rdx = t117;

    // 0x18062598b: mov rcx, rdx
    rcx = v5006;

    // 0x18062598e: shr rcx, 0x3c
    rcx = t118;

    // 0x180625992: mov rsi, rdx
    rsi = v5006;

    // 0x180625995: shr rsi, 0x20
    rsi = t119;

    // 0x180625999: shr rsi, cl
    rsi = t120;

    // 0x1806259a6: add rdi, rax
    rdi = t121;

    // 0x1806259a9: xor rsi, rdx
    rsi = t122;

    // 0x1806259ac: imul rsi, r8
    rsi = t123;

    // 0x1806259ba: mov rdx, r10
    rdx = v4995;

    // 0x1806259bd: xor rdx, rax
    rdx = t124;

    // 0x1806259c0: imul rdx, rax
    rdx = t125;

    // 0x1806259c4: mov rcx, rdx
    rcx = v5067;

    // 0x1806259c7: shr rcx, 0x3c
    rcx = t126;

    // 0x1806259cb: mov r8, rdx
    r8 = v5067;

    // 0x1806259ce: shr r8, 0x20
    r8 = t127;

    // 0x1806259d2: shr r8, cl
    r8 = t128;

    // 0x1806259d5: xor r8, rdx
    r8 = t129;

    // 0x1806259d8: imul r8, rax
    r8 = t130;

    // 0x1806259f7: lea r13, [r12 + rdi]
    r13 = v4674;

    // 0x1806259fb: add r13, r11
    r13 = t131;

    // 0x180625a08: sub rax, r13
    rax = t132;

    // 0x180625a19: xor r8, rsi
    r8 = t133;

    // 0x180625a37: mov r8, r10
    r8 = v4995;

    // 0x180625a3a: xor r8, rdx
    r8 = t134;

    // 0x180625a3d: imul r8, rdx
    r8 = t135;

    // 0x180625a41: mov rcx, r8
    rcx = v5211;

    // 0x180625a44: shr rcx, 0x3c
    rcx = t136;

    // 0x180625a48: mov rbx, r8
    rbx = v5211;

    // 0x180625a4b: shr rbx, 0x20
    rbx = t137;

    // 0x180625a4f: shr rbx, cl
    rbx = t138;

    // 0x180625a52: xor rbx, r8
    rbx = t139;

    // 0x180625a55: imul rbx, rdx
    rbx = t140;

    // 0x180625a59: xor rbx, rsi
    rbx = t141;

    // 0x180625a69: sete r14b
    r14 = t142;

    // 0x180625a7e: mov r8, r10
    r8 = v4995;

    // 0x180625a81: xor r8, rdx
    r8 = t143;

    // 0x180625a84: imul r8, rdx
    r8 = t144;

    // 0x180625a88: mov rcx, r8
    rcx = v5285;

    // 0x180625a8b: shr rcx, 0x3c
    rcx = t145;

    // 0x180625a8f: mov rbx, r8
    rbx = v5285;

    // 0x180625a92: shr rbx, 0x20
    rbx = t146;

    // 0x180625a96: shr rbx, cl
    rbx = t147;

    // 0x180625a99: xor rbx, r8
    rbx = t148;

    // 0x180625a9c: imul rbx, rdx
    rbx = t149;

    // 0x180625aa0: xor rbx, rsi
    rbx = t150;

    // 0x180625ab0: sete r9b
    r9 = t151;

    // 0x180625ac5: mov r8, r10
    r8 = v4995;

    // 0x180625ac8: xor r8, rdx
    r8 = t152;

    // 0x180625acb: imul r8, rdx
    r8 = t153;

    // 0x180625acf: mov rcx, r8
    rcx = v5359;

    // 0x180625ad2: shr rcx, 0x3c
    rcx = t154;

    // 0x180625ad6: mov rbx, r8
    rbx = v5359;

    // 0x180625ad9: shr rbx, 0x20
    rbx = t155;

    // 0x180625add: shr rbx, cl
    rbx = t156;

    // 0x180625ae0: xor rbx, r8
    rbx = t157;

    // 0x180625ae3: imul rbx, rdx
    rbx = t158;

    // 0x180625ae7: xor rbx, rsi
    rbx = t159;

    // 0x180625aea: sub rbx, r11
    rbx = t160;

    // 0x180625aed: sub rbx, r12
    rbx = t161;

    // 0x180625af0: sub rbx, rdi
    rbx = v5414;

    // 0x180625af3: sub rbx, rax
    rbx = v5422;

    // 0x180625b00: add rcx, rbx
    rcx = t162;

    // 0x180625b03: add r13, qword ptr [rbp - 0x1b8]
    r13 = t163;

    // 0x180625b0a: add r13, rax
    r13 = v5448;

    // 0x180625b0d: and r14b, byte ptr [rbp - 0x40]
    r14 = t164;

    // 0x180625b11: and r14b, r9b
    r14 = t165;

    // 0x180625b14: movzx eax, r14b
    rax = t166;

    // 0x180625b1f: add r13, rcx
    r13 = v5456;

    // 0x180625b29: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4359;

    // 0x180625b2d: or rdx, qword ptr [rbp - 0x108]
    rdx = t167;

    // 0x180625b34: mov rsi, qword ptr [rbp - 0x158]
    rsi = v2932;

    // 0x180625b3f: mov r9, qword ptr [rbp - 0x118]
    r9 = v3988;

    // 0x180625b46: sub r10, r9
    r10 = t168;

    // 0x180625b49: mov bl, byte ptr [rbp - 0x68]
    rbx = t169;

    // 0x180625b4e: or rdx, qword ptr [rbp - 0x110]
    rdx = t170;

    // 0x180625b5f: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3537;

    // 0x180625b6a: setne dl
    rdx = t171;

    // 0x180625b6d: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5162;

    // 0x180625b74: or rdi, rax
    rdi = v5482;

    // 0x180625b7e: or dl, bl
    rdx = t171;

    // 0x180625b80: and dl, cl
    rdx = t172;

    // 0x180625b82: mov rax, qword ptr [rbp - 0x1a0]
    rax = v5109;

    // 0x180625b89: or rax, qword ptr [rbp - 0x1a8]
    rax = v4661;

    // 0x180625b97: movzx ecx, dl
    rcx = t173;

    // 0x180625b9a: or rcx, rdi
    rcx = v5617;

    // 0x180625b9d: or rcx, rax
    rcx = t174;

    // 0x180625ba4: imul r10, rcx
    r10 = t175;

    // 0x180625ba8: add r10, r9
    r10 = t176;

    // 0x180625bb2: mov al, byte ptr [rbp - 0x48]
    rax = t93;

    // 0x180625bb5: and al, byte ptr [rbp - 0x50]
    rax = t177;

    // 0x180625bb8: and al, byte ptr [rbp - 0x60]
    rax = t178;

    // 0x180625bc0: movzx eax, al
    rax = t179;

    // 0x180625bc3: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2824;

    // 0x180625bca: and eax, edx
    rax = t180;

    // 0x180625bce: or edx, eax
    rdx = t181;

    // 0x180625bd0: mov rcx, rdx
    rcx = v5714;

    // 0x180625bd3: mov rsi, rdx
    rsi = v5714;

    // 0x180625bdd: mov r11, qword ptr [rbp - 0x70]
    r11 = v3054;

    // 0x180625bfd: mov rax, rcx
    rax = v5738;

    // 0x180625c03: mov r13, rax
    r13 = v5752;

    // 0x180625c06: add rdx, r10
    rdx = v5744;

    // 0x180625c09: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3067;

    // 0x180625c18: add r12, rdx
    r12 = v5759;

    // 0x180625c1b: add r13, r11
    r13 = v5736;

    // 0x180625c37: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4702;

    // 0x180625c61: mov rax, rcx
    rax = v5738;

    // 0x180625c6e: add rdx, rdi
    rdx = v5857;

    // 0x180625c75: add rsi, rdx
    rsi = v5881;

    // 0x180625c7f: sub rax, r11
    rax = v5865;

    // 0x180625c86: sbb rsi, r10
    rsi = v5893;

    // 0x180625c90: mov r15, qword ptr [rbp - 0x38]
    r15 = v4719;

    // 0x180625cbf: seta r14b
    r14 = t113;

    // 0x180625cce: mov r11d, r14d
    r11 = t182;

    // 0x180625cd1: sub r11b, cl
    r11 = t183;

    // 0x180625d31: mov rbx, rax
    rbx = v6213;

    // 0x180625d34: xor rbx, r11
    rbx = v6215;

    // 0x180625d3b: mov rcx, rbx
    rcx = v6226;

    // 0x180625d42: mov r10, rbx
    r10 = v6226;

    // 0x180625d56: mov rdi, rax
    rdi = v6213;

    // 0x180625d59: xor rdi, rsi
    rdi = v6255;

    // 0x180625d60: mov rcx, rdi
    rcx = v6266;

    // 0x180625d67: mov rdx, rdi
    rdx = v6266;

    // 0x180625d9f: mov rdi, rax
    rdi = v6213;

    // 0x180625da2: xor rdi, rsi
    rdi = v6340;

    // 0x180625da9: mov rcx, rdi
    rcx = v6351;

    // 0x180625db0: mov r10, rdi
    r10 = v6351;

    // 0x180625de3: xor rax, rsi
    rax = v6414;

    // 0x180625dea: mov rcx, rax
    rcx = v6423;

    // 0x180625df1: mov rdi, rax
    rdi = v6423;

    // 0x180625e4d: seta r14b
    r14 = t113;

    // 0x180625ec2: mov r14, rdx
    r14 = v6795;

    // 0x180625ec5: xor r14, rbx
    r14 = v6797;

    // 0x180625ecc: mov rcx, r14
    rcx = v6808;

    // 0x180625ed3: mov r11, r14
    r11 = v6808;

    // 0x180625ee7: mov rdi, rdx
    rdi = v6795;

    // 0x180625eea: xor rdi, rsi
    rdi = v6837;

    // 0x180625ef1: mov rcx, rdi
    rcx = v6848;

    // 0x180625ef8: mov r10, rdi
    r10 = v6848;

    // 0x180625f2a: mov r11, rdx
    r11 = v6795;

    // 0x180625f2d: xor r11, rdi
    r11 = v6915;

    // 0x180625f34: mov rcx, r11
    rcx = v6926;

    // 0x180625f3b: mov rbx, r11
    rbx = v6926;

    // 0x180625f5c: or r11, rsi
    r11 = v6908;

    // 0x180625f69: xor rdx, rsi
    rdx = v6989;

    // 0x180625f70: mov rcx, rdx
    rcx = v6998;

    // 0x180625f77: mov rdi, rdx
    rdi = v6998;

    // 0x180625f98: or rcx, r11
    rcx = v6982;

    // 0x180626054: mov rdi, rax
    rdi = v7367;

    // 0x180626057: xor rdi, rsi
    rdi = v7369;

    // 0x18062605e: mov rcx, rdi
    rcx = v7380;

    // 0x180626065: mov rdx, rdi
    rdx = v7380;

    // 0x180626080: mov rdi, rax
    rdi = v7367;

    // 0x180626083: xor rdi, rsi
    rdi = v7420;

    // 0x18062608a: mov rcx, rdi
    rcx = v7431;

    // 0x180626091: mov r11, rdi
    r11 = v7431;

    // 0x1806260bc: mov rdi, rax
    rdi = v7367;

    // 0x1806260bf: xor rdi, rsi
    rdi = v7487;

    // 0x1806260c6: mov rcx, rdi
    rcx = v7498;

    // 0x1806260cd: mov rbx, rdi
    rbx = v7498;

    // 0x1806260f8: xor rax, rsi
    rax = v7554;

    // 0x1806260ff: mov rcx, rax
    rcx = v7563;

    // 0x180626106: mov rdi, rax
    rdi = v7563;

    // 0x180626110: or r11, r10
    r11 = v7480;

    // 0x18062612a: or rax, r11
    rax = v7592;

    // 0x1806261e2: mov r10, rax
    r10 = v7950;

    // 0x1806261e5: xor r10, rsi
    r10 = v7952;

    // 0x1806261ec: mov rcx, r10
    rcx = v7963;

    // 0x1806261f3: mov rdx, r10
    rdx = v7963;

    // 0x180626207: mov r8, rax
    r8 = v7950;

    // 0x18062620a: xor r8, rdi
    r8 = v7992;

    // 0x180626211: mov rcx, r8
    rcx = v8003;

    // 0x180626218: mov r11, r8
    r11 = v8003;

    // 0x180626250: mov rdi, rax
    rdi = v7950;

    // 0x180626253: xor rdi, rsi
    rdi = v8077;

    // 0x18062625a: mov rcx, rdi
    rcx = v8088;

    // 0x180626261: mov r8, rdi
    r8 = v8088;

    // 0x180626294: xor rax, rsi
    rax = v8151;

    // 0x18062629b: mov rcx, rax
    rcx = v8160;

    // 0x1806262a2: mov rdi, rax
    rdi = v8160;

    // 0x1806262a9: shr rdi, cl
    rdi = v8175;

    // 0x1806262f6: mov rdi, qword ptr [rbp - 0x158]
    rdi = v2932;

    // 0x180626344: add rax, qword ptr [rbp - 0x48]
    rax = v8352;

    // 0x180626348: adc rcx, qword ptr [rbp - 0x100]
    rcx = v8365;

    // 0x18062634f: mov rbx, qword ptr [rbp - 0x150]
    rbx = v5837;

    // 0x180626356: imul rcx, rbx
    rcx = v8381;

    // 0x18062635a: imul rax, rbx
    rax = v8373;

    // 0x18062635e: add r13, rax
    r13 = v8395;

    // 0x180626361: adc r12, rcx
    r12 = v8391;

    // 0x180626364: mov dl, byte ptr [rbp - 0xc8]
    rdx = t184;

    // 0x18062636a: and dl, byte ptr [rbp - 0xd0]
    rdx = t185;

    // 0x180626370: and dl, byte ptr [rbp - 0x40]
    rdx = t186;

    // 0x180626373: movzx esi, dl
    rsi = t187;

    // 0x180626376: mov rdx, rdi
    rdx = v8285;

    // 0x180626379: or esi, edx
    rsi = t188;

    // 0x18062637e: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5865;

    // 0x180626388: mov rax, qword ptr [rbp - 0x110]
    rax = v5893;

    // 0x18062639a: mov r14, rsi
    r14 = v8445;

    // 0x18062639d: add rdi, r13
    rdi = v8399;

    // 0x1806263a7: adc rax, r12
    rax = v8407;

    // 0x1806263be: mov rdi, rdx
    rdi = v8435;

    // 0x1806263ce: mov r11, qword ptr [rbp - 0x10]
    r11 = v3145;

    // 0x1806263d2: xor rcx, r11
    rcx = t189;

    // 0x1806263d5: mov rax, qword ptr [rbp - 0x88]
    rax = v3080;

    // 0x1806263dc: sub rcx, rax
    rcx = t190;

    // 0x1806263df: mov r12, qword ptr [rbp - 0x128]
    r12 = v5563;

    // 0x1806263ea: add rcx, rax
    rcx = v8550;

    // 0x1806263f4: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4146;

    // 0x1806263fb: or rcx, qword ptr [rbp - 0x1b0]
    rcx = t191;

    // 0x180626402: mov rax, rcx
    rax = v8587;

    // 0x180626405: mov rdx, rcx
    rdx = v8587;

    // 0x180626408: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3106;

    // 0x18062640c: imul rax, rcx
    rax = t192;

    // 0x18062641a: imul r9, rax
    r9 = t193;

    // 0x180626428: imul r8, rax
    r8 = t194;

    // 0x18062642c: add r9, rcx
    r9 = t195;

    // 0x180626439: imul rax, rcx
    rax = t196;

    // 0x18062643d: add rax, r8
    rax = t197;

    // 0x180626440: mov rsi, qword ptr [rbp - 0x120]
    rsi = v5597;

    // 0x180626447: imul rax, rsi
    rax = v8630;

    // 0x18062644b: add r9, rax
    r9 = t198;

    // 0x18062644e: mov r15, r9
    r15 = v8644;

    // 0x180626451: add rax, rcx
    rax = t199;

    // 0x18062646b: mov r10, qword ptr [rbp - 0x80]
    r10 = v2905;

    // 0x180626475: add r8, r9
    r8 = t200;

    // 0x180626478: sub r8, rax
    r8 = t201;

    // 0x18062647f: add r8, r15
    r8 = v8652;

    // 0x180626489: mov r15, qword ptr [rbp - 0x148]
    r15 = v3132;

    // 0x180626490: mov rcx, r15
    rcx = v8730;

    // 0x180626493: mov r8, qword ptr [rbp - 0x90]
    r8 = v3119;

    // 0x18062649a: sub rcx, r8
    rcx = t202;

    // 0x1806264a1: add rcx, r8
    rcx = v8734;

    // 0x1806264ab: mov rax, rdx
    rax = v8596;

    // 0x1806264ae: mov r8, rdx
    r8 = v8596;

    // 0x1806264b1: mov rcx, r10
    rcx = v8673;

    // 0x1806264b4: imul rax, r10
    rax = t203;

    // 0x1806264c2: imul rdx, rax
    rdx = t204;

    // 0x1806264c6: add rdx, r10
    rdx = t205;

    // 0x1806264c9: mov r10, rdx
    r10 = v8783;

    // 0x1806264cc: mov rdx, rcx
    rdx = v8771;

    // 0x1806264ea: imul rdx, rax
    rdx = t206;

    // 0x1806264ee: add rcx, rdx
    rcx = t207;

    // 0x1806264f1: imul rcx, rsi
    rcx = v8814;

    // 0x1806264f5: add r10, rcx
    r10 = t208;

    // 0x1806264f8: sub rdx, rcx
    rdx = t209;

    // 0x1806264ff: add rdx, r10
    rdx = v8826;

    // 0x180626509: mov rax, r15
    rax = v8730;

    // 0x18062650c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3973;

    // 0x180626510: sub rax, rcx
    rax = t210;

    // 0x180626513: imul rax, qword ptr [rbp - 0x58]
    rax = t211;

    // 0x180626518: add rax, rcx
    rax = t212;

    // 0x180626522: mov rcx, r11
    rcx = v8541;

    // 0x180626525: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3212;

    // 0x18062652c: sub rcx, rdx
    rcx = t213;

    // 0x18062652f: mov rax, rsi
    rax = v8638;

    // 0x180626532: or rax, r8
    rax = t214;

    // 0x180626535: mov r15, r8
    r15 = v8769;

    // 0x18062653f: imul rax, rcx
    rax = t215;

    // 0x180626546: sub r9, rax
    r9 = t216;

    // 0x18062654d: add r9, rax
    r9 = v8934;

    // 0x180626550: add r9, rdx
    r9 = t217;

    // 0x18062655a: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5714;

    // 0x180626561: mov r9, r8
    r9 = v8985;

    // 0x180626564: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3147;

    // 0x180626587: mov rax, r9
    rax = v8991;

    // 0x18062658d: mov rcx, rax
    rcx = v9005;

    // 0x180626590: add rdx, rdi
    rdx = v8997;

    // 0x180626593: mov r12, r8
    r12 = v8985;

    // 0x180626596: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3160;

    // 0x1806265a5: add rsi, rdx
    rsi = v9012;

    // 0x1806265a8: add rcx, r13
    rcx = v8989;

    // 0x1806265b8: mov rax, qword ptr [rbp - 0x38]
    rax = v4719;

    // 0x1806265cd: mov r11, rax
    r11 = v9066;

    // 0x1806265d0: mov r10, rdx
    r10 = v9067;

    // 0x1806265d3: add r10, rdi
    r10 = v9060;

    // 0x1806265d6: sub r11, r13
    r11 = v9071;

    // 0x1806265d9: sbb r10, r8
    r10 = v9075;

    // 0x1806265f4: mov rax, r9
    rax = v8991;

    // 0x1806265fa: add rdx, rdi
    rdx = v9101;

    // 0x180626601: add r12, rdx
    r12 = v9114;

    // 0x180626604: add r11, rax
    r11 = v9109;

    // 0x180626612: add rcx, r11
    rcx = v9154;

    // 0x180626618: sub rax, r11
    rax = v9109;

    // 0x18062661b: sbb r12, r10
    r12 = v9126;

    // 0x180626628: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3595;

    // 0x18062662f: movdqu xmm1, xmmword ptr [rdx + rdi]
    zmm1 = 0x0;

    // 0x180626643: add rax, rcx
    rax = v9158;

    // 0x180626657: mov rax, r15
    rax = v8921;

    // 0x18062665a: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3173;

    // 0x180626688: add rcx, rsi
    rcx = v9255;

    // 0x180626692: sub rdx, rsi
    rdx = v9269;

    // 0x18062669c: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x1806266a1: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x1806266d7: mov r11, rcx
    r11 = v9373;

    // 0x1806266e3: mov rcx, r14
    rcx = v9326;

    // 0x1806266f1: mov rsi, r10
    rsi = v9344;

    // 0x1806266f8: mov rcx, r15
    rcx = v9355;

    // 0x180626706: mov rcx, r11
    rcx = v9377;

    // 0x18062679d: mov rdi, rdx
    rdi = v9718;

    // 0x1806267a0: xor rdi, rsi
    rdi = v9720;

    // 0x1806267a7: mov rcx, rdi
    rcx = v9731;

    // 0x1806267ae: mov rax, rdi
    rax = v9731;

    // 0x1806267c2: mov r9, rdx
    r9 = v9718;

    // 0x1806267c5: xor r9, r8
    r9 = v9760;

    // 0x1806267cc: mov rcx, r9
    rcx = v9771;

    // 0x1806267d3: mov rbx, r9
    rbx = v9771;

    // 0x180626805: mov r8, rdx
    r8 = v9718;

    // 0x180626808: xor r8, rdi
    r8 = v9838;

    // 0x18062680f: mov rcx, r8
    rcx = v9849;

    // 0x180626816: mov r9, r8
    r9 = v9849;

    // 0x180626841: xor rdx, r8
    rdx = v9905;

    // 0x180626848: mov rcx, rdx
    rcx = v9914;

    // 0x18062684f: mov r9, rdx
    r9 = v9914;

    // 0x180626870: or rax, rsi
    rax = v9831;

    // 0x180626875: or rax, rdi
    rax = v9898;

    // 0x180626882: mov rax, r15
    rax = v9355;

    // 0x18062688d: mov rsi, r11
    rsi = v9377;

    // 0x180626894: mov rax, r14
    rax = v9326;

    // 0x18062689f: mov rax, r10
    rax = v9344;

    // 0x1806268ad: mov rcx, r15
    rcx = v9355;

    // 0x1806268b8: mov rdx, r11
    rdx = v9377;

    // 0x1806268bf: mov rcx, r14
    rcx = v9326;

    // 0x1806268cd: mov rcx, r10
    rcx = v9344;

    // 0x1806268fe: mov rsi, r15
    rsi = v9355;

    // 0x18062690c: mov rsi, r11
    rsi = v9377;

    // 0x180626913: mov r9, r14
    r9 = v9326;

    // 0x180626921: mov r9, r10
    r9 = v9344;

    // 0x18062696a: mov rdi, rdx
    rdi = v10402;

    // 0x18062696d: xor rdi, rsi
    rdi = v10404;

    // 0x180626974: mov rcx, rdi
    rcx = v10415;

    // 0x18062697b: mov rax, rdi
    rax = v10415;

    // 0x180626992: mov r8, rdx
    r8 = v10402;

    // 0x180626995: xor r8, rdi
    r8 = v10451;

    // 0x18062699c: mov rcx, r8
    rcx = v10462;

    // 0x1806269a3: mov r9, r8
    r9 = v10462;

    // 0x1806269d8: mov rdi, rdx
    rdi = v10402;

    // 0x1806269db: xor rdi, rsi
    rdi = v10529;

    // 0x1806269e2: mov rcx, rdi
    rcx = v10540;

    // 0x1806269e9: mov r8, rdi
    r8 = v10540;

    // 0x180626a1c: xor rdx, rsi
    rdx = v10603;

    // 0x180626a23: mov rcx, rdx
    rcx = v10612;

    // 0x180626a2a: mov rdi, rdx
    rdi = v10612;

    // 0x180626a43: mov rsi, rax
    rsi = v10661;

    // 0x180626a59: mov rdi, r11
    rdi = v9377;

    // 0x180626a5c: mov rcx, r11
    rcx = v9377;

    // 0x180626a63: mov r11, r15
    r11 = v9355;

    // 0x180626a78: mov rcx, r15
    rcx = v9355;

    // 0x180626a86: mov r8, rdi
    r8 = v10686;

    // 0x180626a91: mov rsi, r14
    rsi = v9326;

    // 0x180626a94: mov r15, r14
    r15 = v9326;

    // 0x180626a9b: mov rcx, r10
    rcx = v9344;

    // 0x180626aaa: mov r13, r11
    r13 = v10697;

    // 0x180626ab5: mov rdx, r14
    rdx = v9326;

    // 0x180626aff: mov r8, rsi
    r8 = v10773;

    // 0x180626b46: mov rdi, rdx
    rdi = v11105;

    // 0x180626b49: xor rdi, rax
    rdi = v11107;

    // 0x180626b50: mov rcx, rdi
    rcx = v11118;

    // 0x180626b57: mov rsi, rdi
    rsi = v11118;

    // 0x180626b72: mov r9, rdx
    r9 = v11105;

    // 0x180626b75: xor r9, rdi
    r9 = v11158;

    // 0x180626b7c: mov rcx, r9
    rcx = v11169;

    // 0x180626b83: mov rax, r9
    rax = v11169;

    // 0x180626bb5: mov rdi, rdx
    rdi = v11105;

    // 0x180626bb8: xor rdi, rsi
    rdi = v11236;

    // 0x180626bbf: mov rcx, rdi
    rcx = v11247;

    // 0x180626bc6: mov r9, rdi
    r9 = v11247;

    // 0x180626bf8: xor rdx, rdi
    rdx = v11314;

    // 0x180626bff: mov rcx, rdx
    rcx = v11323;

    // 0x180626c06: mov rsi, rdx
    rsi = v11323;

    // 0x180626c2b: mov rax, qword ptr [rbp - 0xb8]
    rax = v10735;

    // 0x180626c41: mov rsi, rax
    rsi = v11415;

    // 0x180626cab: mov r8, rdx
    r8 = v11610;

    // 0x180626cae: xor r8, rdi
    r8 = v11612;

    // 0x180626cb5: mov rcx, r8
    rcx = v11623;

    // 0x180626cbc: mov rsi, r8
    rsi = v11623;

    // 0x180626cd0: mov r10, rdx
    r10 = v11610;

    // 0x180626cd3: xor r10, r9
    r10 = v11652;

    // 0x180626cda: mov rcx, r10
    rcx = v11663;

    // 0x180626ce1: mov rax, r10
    rax = v11663;

    // 0x180626d13: mov r8, rdx
    r8 = v11610;

    // 0x180626d16: xor r8, rsi
    r8 = v11730;

    // 0x180626d1d: mov rcx, r8
    rcx = v11741;

    // 0x180626d24: mov r9, r8
    r9 = v11741;

    // 0x180626d45: or rsi, rdi
    rsi = v11723;

    // 0x180626d52: xor rdx, rdi
    rdx = v11804;

    // 0x180626d59: mov rcx, rdx
    rcx = v11813;

    // 0x180626d60: mov r8, rdx
    r8 = v11813;

    // 0x180626d83: or rax, rsi
    rax = v11797;

    // 0x180626dae: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v9411;

    // 0x180626dba: mov r8, rdi
    r8 = v11953;

    // 0x180626dbd: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9440;

    // 0x180626e23: mov rdx, rax
    rdx = v12132;

    // 0x180626e26: xor rdx, rdi
    rdx = v12134;

    // 0x180626e2d: mov rcx, rdx
    rcx = v12145;

    // 0x180626e34: mov rsi, rdx
    rsi = v12145;

    // 0x180626e4b: mov r9, rax
    r9 = v12132;

    // 0x180626e4e: xor r9, r8
    r9 = v12181;

    // 0x180626e55: mov rcx, r9
    rcx = v12192;

    // 0x180626e5c: mov rdx, r9
    rdx = v12192;

    // 0x180626e7e: mov r8, rax
    r8 = v12132;

    // 0x180626e81: xor r8, rdi
    r8 = v12243;

    // 0x180626e88: mov rcx, r8
    rcx = v12254;

    // 0x180626e8f: mov r9, r8
    r9 = v12254;

    // 0x180626ebd: or rsi, rcx
    rsi = v12285;

    // 0x180626eca: xor rax, rdi
    rax = v12326;

    // 0x180626ed1: mov rcx, rax
    rcx = v12335;

    // 0x180626ed8: mov r8, rax
    r8 = v12335;

    // 0x180626efb: or rax, rsi
    rax = v12319;

    // 0x180626f05: mov rax, qword ptr [rbp - 0xd8]
    rax = v8226;

    // 0x180626f19: mov r10, qword ptr [rbp - 0x10]
    r10 = v10697;

    // 0x180626f23: mov r11, qword ptr [rbp - 0x30]
    r11 = v9326;

    // 0x180626fbe: mov rdx, rax
    rdx = v12719;

    // 0x180626fc1: xor rdx, rdi
    rdx = v12721;

    // 0x180626fc8: mov rcx, rdx
    rcx = v12732;

    // 0x180626fcf: mov rsi, rdx
    rsi = v12732;

    // 0x180626fe6: mov r9, rax
    r9 = v12719;

    // 0x180626fe9: xor r9, r8
    r9 = v12768;

    // 0x180626ff0: mov rcx, r9
    rcx = v12779;

    // 0x180626ff7: mov rdx, r9
    rdx = v12779;

    // 0x180627019: mov r9, rax
    r9 = v12719;

    // 0x18062701c: xor r9, r8
    r9 = v12830;

    // 0x180627023: mov rcx, r9
    rcx = v12841;

    // 0x18062702a: mov rdi, r9
    rdi = v12841;

    // 0x18062705c: xor rax, rsi
    rax = v12908;

    // 0x180627063: mov rcx, rax
    rcx = v12917;

    // 0x18062706a: mov r8, rax
    r8 = v12917;

    // 0x1806270a6: mov rsi, r11
    rsi = v12456;

    // 0x1806270b0: mov rcx, r10
    rcx = v12445;

    // 0x1806270ba: mov r14, r10
    r14 = v12445;

    // 0x1806270c2: mov r15, r11
    r15 = v12456;

    // 0x180627141: mov rdi, rax
    rdi = v13268;

    // 0x180627144: xor rdi, rdx
    rdi = v13270;

    // 0x18062714b: mov rcx, rdi
    rcx = v13281;

    // 0x180627152: mov rsi, rdi
    rsi = v13281;

    // 0x18062716d: mov r8, rax
    r8 = v13268;

    // 0x180627170: xor r8, rdi
    r8 = v13321;

    // 0x180627177: mov rcx, r8
    rcx = v13332;

    // 0x18062717e: mov rdx, r8
    rdx = v13332;

    // 0x18062719c: mov r9, rax
    r9 = v13268;

    // 0x18062719f: xor r9, r8
    r9 = v13379;

    // 0x1806271a6: mov rcx, r9
    rcx = v13390;

    // 0x1806271ad: mov rdi, r9
    rdi = v13390;

    // 0x1806271df: xor rax, rsi
    rax = v13457;

    // 0x1806271e6: mov rcx, rax
    rcx = v13466;

    // 0x1806271ed: mov r8, rax
    r8 = v13466;

    // 0x180627229: mov rsi, r11
    rsi = v12456;

    // 0x180627235: mov r8, r10
    r8 = v12445;

    // 0x180627242: mov rax, r11
    rax = v12456;

    // 0x18062724e: mov rdi, r10
    rdi = v12445;

    // 0x180627281: mov rsi, r11
    rsi = v12456;

    // 0x1806272cb: mov rdi, rax
    rdi = v13825;

    // 0x1806272ce: xor rdi, rsi
    rdi = v13827;

    // 0x1806272d5: mov rcx, rdi
    rcx = v13838;

    // 0x1806272dc: mov rdx, rdi
    rdx = v13838;

    // 0x1806272e3: shr rdx, cl
    rdx = v13853;

    // 0x1806272f7: mov r8, rax
    r8 = v13825;

    // 0x1806272fa: xor r8, rsi
    r8 = v13878;

    // 0x180627301: mov rcx, r8
    rcx = v13889;

    // 0x180627308: mov rdi, r8
    rdi = v13889;

    // 0x180627326: mov r9, rax
    r9 = v13825;

    // 0x180627329: xor r9, r8
    r9 = v13936;

    // 0x180627330: mov rcx, r9
    rcx = v13947;

    // 0x180627337: mov rsi, r9
    rsi = v13947;

    // 0x180627362: xor rax, rdi
    rax = v14003;

    // 0x180627369: mov rcx, rax
    rcx = v14012;

    // 0x180627370: mov r8, rax
    r8 = v14012;

    // 0x180627387: or rcx, r10
    rcx = v13978;

    // 0x1806273a3: or rax, rcx
    rax = v14050;

    // 0x1806273ad: mov rsi, r15
    rsi = v13048;

    // 0x1806273b9: mov r8, r14
    r8 = v13037;

    // 0x1806273c6: mov rax, r15
    rax = v13048;

    // 0x1806273d2: mov rdi, r14
    rdi = v13037;

    // 0x180627405: mov rsi, r15
    rsi = v13048;

    // 0x18062740c: mov r10, r14
    r10 = v13037;

    // 0x180627452: mov rdx, rax
    rdx = v14385;

    // 0x180627455: xor rdx, rdi
    rdx = v14387;

    // 0x18062745c: mov rcx, rdx
    rcx = v14398;

    // 0x180627463: mov rsi, rdx
    rsi = v14398;

    // 0x18062747a: mov r9, rax
    r9 = v14385;

    // 0x18062747d: xor r9, r8
    r9 = v14434;

    // 0x180627484: mov rcx, r9
    rcx = v14445;

    // 0x18062748b: mov rdx, r9
    rdx = v14445;

    // 0x1806274ad: mov r9, rax
    r9 = v14385;

    // 0x1806274b0: xor r9, r8
    r9 = v14496;

    // 0x1806274b7: mov rcx, r9
    rcx = v14507;

    // 0x1806274be: mov rdi, r9
    rdi = v14507;

    // 0x1806274f0: xor rax, rsi
    rax = v14574;

    // 0x1806274f7: mov rcx, rax
    rcx = v14583;

    // 0x1806274fe: mov r8, rax
    r8 = v14583;

    // 0x180627537: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9344;

    // 0x18062753e: mov rcx, rdx
    rcx = v14670;

    // 0x18062754b: mov r9, qword ptr [rbp - 0x28]
    r9 = v10686;

    // 0x18062754f: mov r8, r9
    r8 = v14690;

    // 0x18062755c: mov rax, rdx
    rax = v14670;

    // 0x18062755f: mov r11, rdx
    r11 = v14670;

    // 0x18062756c: mov rdx, r9
    rdx = v14690;

    // 0x18062756f: mov r12, r9
    r12 = v14690;

    // 0x1806275a0: mov rcx, r11
    rcx = v14719;

    // 0x1806275a7: mov r10, r12
    r10 = v14739;

    // 0x1806275f2: mov rdi, rax
    rdi = v14952;

    // 0x1806275f5: xor rdi, rsi
    rdi = v14954;

    // 0x1806275fc: mov rcx, rdi
    rcx = v14965;

    // 0x180627603: mov rdx, rdi
    rdx = v14965;

    // 0x18062761a: mov r8, rax
    r8 = v14952;

    // 0x18062761d: xor r8, rdi
    r8 = v15001;

    // 0x180627624: mov rcx, r8
    rcx = v15012;

    // 0x18062762b: mov r9, r8
    r9 = v15012;

    // 0x180627660: mov rdi, rax
    rdi = v14952;

    // 0x180627663: xor rdi, rsi
    rdi = v15079;

    // 0x18062766a: mov rcx, rdi
    rcx = v15090;

    // 0x180627671: mov r8, rdi
    r8 = v15090;

    // 0x1806276a4: xor rax, rsi
    rax = v15153;

    // 0x1806276ab: mov rcx, rax
    rcx = v15162;

    // 0x1806276b2: mov rdi, rax
    rdi = v15162;

    // 0x1806276ed: mov rbx, r11
    rbx = v14719;

    // 0x18062770a: mov r13, r12
    r13 = v14739;

    // 0x18062771d: mov r10, r15
    r10 = v13048;

    // 0x180627730: mov r12, r14
    r12 = v13037;

    // 0x18062777c: mov r10, rbx
    r10 = v15261;

    // 0x18062778e: mov rbx, r13
    rbx = v15297;

    // 0x1806277db: mov rsi, rdx
    rsi = v15624;

    // 0x1806277de: xor rsi, r9
    rsi = v15626;

    // 0x1806277e5: mov rcx, rsi
    rcx = v15637;

    // 0x1806277ec: mov r8, rsi
    r8 = v15637;

    // 0x180627803: mov r14, rdx
    r14 = v15624;

    // 0x180627806: xor r14, r11
    r14 = v15673;

    // 0x18062780d: mov rcx, r14
    rcx = v15684;

    // 0x180627814: mov rsi, r14
    rsi = v15684;

    // 0x18062784b: mov r9, rdx
    r9 = v15624;

    // 0x18062784e: xor r9, r8
    r9 = v15751;

    // 0x180627855: mov rcx, r9
    rcx = v15762;

    // 0x18062785c: mov r11, r9
    r11 = v15762;

    // 0x18062788f: xor rdx, r8
    rdx = v15825;

    // 0x180627896: mov rcx, rdx
    rcx = v15834;

    // 0x18062789d: mov r9, rdx
    r9 = v15834;

    // 0x1806278d3: mov r13, rbx
    r13 = v15512;

    // 0x1806278e3: mov r14, r10
    r14 = v15483;

    // 0x1806278f4: mov r10, rbx
    r10 = v15512;

    // 0x180627904: mov r13, r14
    r13 = v15944;

    // 0x180627993: mov r9, rdx
    r9 = v16216;

    // 0x180627996: xor r9, r8
    r9 = v16218;

    // 0x18062799d: mov rcx, r9
    rcx = v16229;

    // 0x1806279a4: mov rsi, r9
    rsi = v16229;

    // 0x1806279b8: mov r14, rdx
    r14 = v16216;

    // 0x1806279bb: xor r14, r11
    r14 = v16258;

    // 0x1806279c2: mov rcx, r14
    rcx = v16269;

    // 0x1806279c9: mov r15, r14
    r15 = v16269;

    // 0x180627a03: mov r9, rdx
    r9 = v16216;

    // 0x180627a06: xor r9, r8
    r9 = v16343;

    // 0x180627a0d: mov rcx, r9
    rcx = v16354;

    // 0x180627a14: mov r11, r9
    r11 = v16354;

    // 0x180627a47: xor rdx, r8
    rdx = v16417;

    // 0x180627a4e: mov rcx, rdx
    rcx = v16426;

    // 0x180627a55: mov r9, rdx
    r9 = v16426;

    // 0x180627b38: mov r9, rdx
    r9 = v16786;

    // 0x180627b3b: xor r9, rsi
    r9 = v16788;

    // 0x180627b42: mov rcx, r9
    rcx = v16799;

    // 0x180627b49: mov r8, r9
    r8 = v16799;

    // 0x180627b50: shr r8, cl
    r8 = v16814;

    // 0x180627b64: mov r11, rdx
    r11 = v16786;

    // 0x180627b67: xor r11, r9
    r11 = v16839;

    // 0x180627b6e: mov rcx, r11
    rcx = v16850;

    // 0x180627b75: mov rsi, r11
    rsi = v16850;

    // 0x180627b93: mov r14, rdx
    r14 = v16786;

    // 0x180627b96: xor r14, r11
    r14 = v16897;

    // 0x180627b9d: mov rcx, r14
    rcx = v16908;

    // 0x180627ba4: mov r9, r14
    r9 = v16908;

    // 0x180627bd6: xor rdx, r8
    rdx = v16975;

    // 0x180627bdd: mov rcx, rdx
    rcx = v16984;

    // 0x180627be4: mov r11, rdx
    r11 = v16984;

    // 0x180627beb: shr r11, cl
    r11 = v16999;

    // 0x180627c20: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6489;

    // 0x180627cbd: mov rsi, rdx
    rsi = v17326;

    // 0x180627cc0: xor rsi, rax
    rsi = v17328;

    // 0x180627cc7: mov rcx, rsi
    rcx = v17339;

    // 0x180627cce: mov rdi, rsi
    rdi = v17339;

    // 0x180627cd5: shr rdi, cl
    rdi = v17354;

    // 0x180627ce9: mov r8, rdx
    r8 = v17326;

    // 0x180627cec: xor r8, rax
    r8 = v17379;

    // 0x180627cf3: mov rcx, r8
    rcx = v17390;

    // 0x180627cfa: mov rsi, r8
    rsi = v17390;

    // 0x180627d18: mov r10, rdx
    r10 = v17326;

    // 0x180627d1b: xor r10, r9
    r10 = v17437;

    // 0x180627d22: mov rcx, r10
    rcx = v17448;

    // 0x180627d29: mov r8, r10
    r8 = v17448;

    // 0x180627d54: xor rdx, r9
    rdx = v17504;

    // 0x180627d5b: mov rcx, rdx
    rcx = v17513;

    // 0x180627d62: mov r10, rdx
    r10 = v17513;

    // 0x180627d90: mov r8, qword ptr [rbp - 0x78]
    r8 = v10006;

    // 0x180627d9a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10035;

    // 0x180627da3: mov r9, rdx
    r9 = v17599;

    // 0x180627da6: mov r14, qword ptr [rbp - 0x48]
    r14 = v10087;

    // 0x180627db7: mov r10, r8
    r10 = v17620;

    // 0x180627dc4: mov r9, qword ptr [rbp - 0xd0]
    r9 = v10116;

    // 0x180627dd4: mov r11, r9
    r11 = v17650;

    // 0x180627e15: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10235;

    // 0x180627e39: mov r8, rdx
    r8 = v17814;

    // 0x180627e3c: xor r8, r10
    r8 = v17816;

    // 0x180627e43: mov rcx, r8
    rcx = v17827;

    // 0x180627e4a: mov r9, r8
    r9 = v17827;

    // 0x180627e61: mov rbx, rdx
    rbx = v17814;

    // 0x180627e64: xor rbx, r11
    rbx = v17863;

    // 0x180627e6b: mov rcx, rbx
    rcx = v17874;

    // 0x180627e72: mov r8, rbx
    r8 = v17874;

    // 0x180627ea7: mov r10, rdx
    r10 = v17814;

    // 0x180627eaa: xor r10, r9
    r10 = v17941;

    // 0x180627eb1: mov rcx, r10
    rcx = v17952;

    // 0x180627eb8: mov r11, r10
    r11 = v17952;

    // 0x180627eeb: xor rdx, r9
    rdx = v18015;

    // 0x180627ef2: mov rcx, rdx
    rcx = v18024;

    // 0x180627ef9: mov r10, rdx
    r10 = v18024;

    // 0x180627f27: mov r15, rdx
    r15 = v18096;

    // 0x180627f2a: mov r12, qword ptr [rbp - 0x28]
    r12 = v10686;

    // 0x180627f2e: mov rdx, r12
    rdx = v18105;

    // 0x180627f3a: mov r11, r13
    r11 = v15993;

    // 0x180627f47: mov rcx, r12
    rcx = v18105;

    // 0x180627f55: mov r8, r13
    r8 = v15993;

    // 0x180627fb7: mov rdx, r12
    rdx = v18260;

    // 0x180627fd5: mov r8, rdx
    r8 = v18379;

    // 0x180627fd8: xor r8, r10
    r8 = v18381;

    // 0x180627fdf: mov rcx, r8
    rcx = v18392;

    // 0x180627fe6: mov r9, r8
    r9 = v18392;

    // 0x180627ff3: mov r11, rdx
    r11 = v18379;

    // 0x180628000: xor r11, rbx
    r11 = v18430;

    // 0x180628007: mov rcx, r11
    rcx = v18439;

    // 0x18062800e: mov r8, r11
    r8 = v18439;

    // 0x180628046: mov r10, rdx
    r10 = v18379;

    // 0x180628049: xor r10, r9
    r10 = v18506;

    // 0x180628050: mov rcx, r10
    rcx = v18517;

    // 0x180628057: mov r11, r10
    r11 = v18517;

    // 0x18062808a: xor rdx, r9
    rdx = v18574;

    // 0x180628091: mov rcx, rdx
    rcx = v18589;

    // 0x180628098: mov r10, rdx
    r10 = v18589;

    // 0x1806280b1: mov rdx, rcx
    rdx = v18638;

    // 0x1806280c7: or rsi, rdi
    rsi = v17544;

    // 0x1806280d3: mov r13, qword ptr [rbp - 0xa8]
    r13 = v15234;

    // 0x1806280dd: mov r11, qword ptr [rbp - 0x38]
    r11 = v14098;

    // 0x1806280f4: or rsi, rax
    rsi = v17479;

    // 0x180628100: mov rax, rcx
    rax = v18738;

    // 0x180628115: mov rcx, r9
    rcx = v18701;

    // 0x180628120: mov r8, rax
    r8 = v18758;

    // 0x18062812b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v12405;

    // 0x180628140: mov rdx, qword ptr [rbp - 0x80]
    rdx = v11372;

    // 0x180628144: or rdx, qword ptr [rbp - 0x98]
    rdx = v11218;

    // 0x180628157: mov rcx, r15
    rcx = v18103;

    // 0x18062815f: mov r9, rsi
    r9 = v18810;

    // 0x180628170: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v16498;

    // 0x18062817d: mov r15, rsi
    r15 = v18911;

    // 0x180628185: or rdx, qword ptr [rbp - 0x88]
    rdx = v11296;

    // 0x180628190: mov r10, rsi
    r10 = v18952;

    // 0x180628193: mov r14, rcx
    r14 = v18865;

    // 0x1806281a3: mov rsi, qword ptr [rbp - 0x170]
    rsi = v12986;

    // 0x1806281aa: or rsi, qword ptr [rbp - 0x178]
    rsi = v12948;

    // 0x1806281c2: mov rdi, r10
    rdi = v18954;

    // 0x1806281cc: mov r10, r9
    r10 = v18882;

    // 0x1806281d1: mov r11, qword ptr [rbp - 0x78]
    r11 = v18694;

    // 0x1806281e9: or rsi, qword ptr [rbp - 0xf0]
    rsi = v12872;

    // 0x180628207: mov r13, qword ptr [rbp - 0x10]
    r13 = v18701;

    // 0x180628216: mov rbx, rsi
    rbx = v19094;

    // 0x180628219: mov r9, qword ptr [rbp - 0x198]
    r9 = v9991;

    // 0x18062822c: mov r10, r8
    r10 = v18796;

    // 0x180628236: mov rdx, r11
    rdx = v19028;

    // 0x18062823c: mov r8, qword ptr [rbp - 0x108]
    r8 = v7635;

    // 0x180628263: mov r11, rbx
    r11 = v19151;

    // 0x180628270: mov rdi, qword ptr [rbp - 0x68]
    rdi = v18740;

    // 0x1806282b8: mov r8, rcx
    r8 = v19417;

    // 0x1806282c2: mov rbx, rdi
    rbx = v19283;

    // 0x1806282e2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7063;

    // 0x1806282f4: mov r8, qword ptr [rbp - 0x160]
    r8 = v18812;

    // 0x1806282fe: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v18954;

    // 0x18062830c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v18796;

    // 0x180628332: mov rcx, qword ptr [rbp - 0x90]
    rcx = v18670;

    // 0x18062833c: mov rax, qword ptr [rbp - 0x78]
    rax = v18694;

    // 0x180628355: mov r10, qword ptr [rbp - 0xf0]
    r10 = v19222;

    // 0x18062835f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v15906;

    // 0x180628377: mov rsi, rax
    rsi = v19607;

    // 0x180628380: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v11883;

    // 0x180628387: mov rax, qword ptr [rbp - 0x40]
    rax = v12405;

    // 0x180628394: mov r12, qword ptr [rbp - 0x10]
    r12 = v18701;

    // 0x1806283a4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v19151;

    // 0x1806283b0: mov r10, qword ptr [rbp - 0x130]
    r10 = v13535;

    // 0x1806283b7: or r10, qword ptr [rbp - 0x138]
    r10 = v13497;

    // 0x1806283d4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v19417;

    // 0x1806283fe: mov rdx, rcx
    rdx = v19842;

    // 0x180628451: mov rbx, r12
    rbx = v19787;

    // 0x18062847a: or r10, qword ptr [rbp - 0xf8]
    r10 = v13421;

    // 0x180628499: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v12427;

    // 0x1806284b3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14098;

    // 0x1806284c6: mov rax, qword ptr [rbp - 0x1c0]
    rax = v17053;

    // 0x1806284cd: or rax, qword ptr [rbp - 0x1c8]
    rax = v17015;

    // 0x1806284d4: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7635;

    // 0x1806284db: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v16498;

    // 0x1806284f3: mov rdi, qword ptr [rbp - 0x140]
    rdi = v18956;

    // 0x1806284fa: mov r14, qword ptr [rbp - 0x90]
    r14 = v18670;

    // 0x180628509: mov rbx, qword ptr [rbp - 0x78]
    rbx = v18694;

    // 0x180628510: mov r8, qword ptr [rbp - 0x68]
    r8 = v18740;

    // 0x180628568: or rax, qword ptr [rbp - 0x1d0]
    rax = v16939;

    // 0x18062857a: mov rax, qword ptr [rbp - 0xc0]
    rax = v17080;

    // 0x18062859b: mov rax, qword ptr [rbp - 0x60]
    rax = v14652;

    // 0x18062859f: or rax, qword ptr [rbp - 0x1d8]
    rax = v14614;

    // 0x1806285c8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v19417;

    // 0x1806285fc: mov r12, qword ptr [rbp - 0x10]
    r12 = v20211;

    // 0x18062863b: mov rax, qword ptr [rbp - 0x60]
    rax = v20573;

    // 0x18062863f: or rax, qword ptr [rbp - 0x1e0]
    rax = v14538;

    // 0x18062864a: mov r9, rdi
    r9 = v20841;

    // 0x18062864d: mov r11, qword ptr [rbp - 0xc0]
    r11 = v17080;

    // 0x180628666: mov rax, qword ptr [rbp - 0x100]
    rax = v10715;

    // 0x18062866d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v18954;

    // 0x18062867f: mov rax, qword ptr [rbp - 0xd8]
    rax = v20229;

    // 0x18062868e: mov r8, rax
    r8 = v20909;

    // 0x180628691: mov rdx, qword ptr [rbp - 0x90]
    rdx = v18670;

    // 0x18062869e: mov rax, qword ptr [rbp - 0x40]
    rax = v12405;

    // 0x1806286a8: mov rax, qword ptr [rbp - 0x38]
    rax = v14098;

    // 0x1806286be: mov r8, qword ptr [rbp - 0x170]
    r8 = v19518;

    // 0x1806286cf: mov rax, qword ptr [rbp - 0xa8]
    rax = v15234;

    // 0x1806286d6: mov rdi, r9
    rdi = v20843;

    // 0x1806286e4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v18694;

    // 0x1806286ed: mov rdx, qword ptr [rbp - 0x68]
    rdx = v18740;

    // 0x180628732: mov rdx, qword ptr [rbp - 0x80]
    rdx = v19417;

    // 0x18062875d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v20211;

    // 0x180628775: mov r10, r9
    r10 = v20843;

    // 0x180628785: mov rcx, qword ptr [rbp - 0x100]
    rcx = v10715;

    // 0x18062878e: mov rdx, rax
    rdx = v21373;

    // 0x1806287ff: mov rcx, qword ptr [rbp - 0x30]
    rcx = v18796;

    // 0x180628805: mov r15, qword ptr [rbp - 0xf8]
    r15 = v20167;

    // 0x18062880f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v19151;

    // 0x18062881f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12405;

    // 0x180628834: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14098;

    // 0x18062884c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v11883;

    // 0x180628876: add rcx, qword ptr [rbp - 0x1e8]
    rcx = v21742;

    // 0x18062887d: imul rcx, qword ptr [rbp - 0x120]
    rcx = v21746;

    // 0x180628885: mov rax, qword ptr [rbp - 0x1f0]
    rax = v9284;

    // 0x18062888c: add rax, rcx
    rax = v21754;

    // 0x18062888f: mov r14, qword ptr [rbp - 0x1f8]
    r14 = v9269;

    // 0x1806288a1: add r14, rax
    r14 = v21760;

    // 0x1806288a4: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5714;

    // 0x1806288ab: mov r9, rdi
    r9 = v21790;

    // 0x1806288ae: mov r11, qword ptr [rbp - 0x268]
    r11 = v3186;

    // 0x1806288cd: mov rax, rdi
    rax = v21796;

    // 0x1806288d3: mov rbx, rax
    rbx = v21806;

    // 0x1806288da: mov rax, rdi
    rax = v21796;

    // 0x1806288dd: add rdx, rsi
    rdx = v21813;

    // 0x1806288e0: mov rcx, qword ptr [rbp - 0x270]
    rcx = v3199;

    // 0x1806288ef: add r10, rdx
    r10 = v21819;

    // 0x1806288f2: add rbx, r11
    rbx = v21794;

    // 0x180628913: mov rsi, rax
    rsi = v21869;

    // 0x180628916: add rdx, rdi
    rdx = v21863;

    // 0x18062891d: add r9, rdx
    r9 = v21876;

    // 0x180628920: sub rax, r11
    rax = v21869;

    // 0x180628927: mov rax, r9
    rax = v21888;

    // 0x18062892a: sbb rax, rcx
    rax = v21915;

    // 0x180628944: mov rax, qword ptr [rbp - 0x248]
    rax = v5493;

    // 0x18062894b: add rax, r8
    rax = t218;

    // 0x18062894e: add rax, 0x63e19
    rax = t219;

    // 0x180628958: mov r11, qword ptr [rbp - 0x258]
    r11 = v2673;

    // 0x180628962: mov rax, qword ptr [rbp - 0x188]
    rax = v5648;

    // 0x18062896d: mov rax, qword ptr [rbp - 0x118]
    rax = v8482;

    // 0x180628978: mov rax, qword ptr [rbp - 0x110]
    rax = v8501;

    // 0x180628983: mov rax, qword ptr [rbp - 0x230]
    rax = v8566;

    // 0x18062898e: mov rax, qword ptr [rbp - 0x228]
    rax = v8711;

    // 0x180628999: mov rax, qword ptr [rbp - 0x220]
    rax = v8748;

    // 0x1806289a7: mov rax, qword ptr [rbp - 0x218]
    rax = v8846;

    // 0x1806289b5: mov rax, qword ptr [rbp - 0x148]
    rax = v8881;

    // 0x1806289c3: mov rax, qword ptr [rbp - 0x210]
    rax = v8966;

    // 0x1806289d1: mov rax, qword ptr [rbp - 0x208]
    rax = v9215;

    // 0x1806289df: mov rax, qword ptr [rbp - 0x200]
    rax = v9234;

    // 0x180628a3f: mov rcx, qword ptr [rbp - 0x198]
    rcx = v9991;

    // 0x180628a6c: and r14, rax
    r14 = v22298;

    // 0x180628a91: and rax, r14
    rax = v22347;

    // 0x180628ab5: and r13, rax
    r13 = v22396;

    // 0x180628ab8: mov rax, qword ptr [rbp - 0xd0]
    rax = v18954;

    // 0x180628ac8: mov rax, r15
    rax = v21607;

    // 0x180628acb: mov r14, r15
    r14 = v21607;

    // 0x180628ad1: mov r15, r13
    r15 = v22422;

    // 0x180628ae5: mov rdx, r15
    rdx = v22443;

    // 0x180628aeb: sbb r14, -1
    r14 = v22451;

    // 0x180628af9: mov rax, qword ptr [rbp - 0x30]
    rax = v18796;

    // 0x180628b0a: mov rax, qword ptr [rbp - 0x98]
    rax = v19151;

    // 0x180628b1e: mov rax, qword ptr [rbp - 0x40]
    rax = v12405;

    // 0x180628b28: mov rax, qword ptr [rbp - 0x60]
    rax = v20843;

    // 0x180628b49: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14098;

    // 0x180628b60: and rcx, rax
    rcx = v22639;

    // 0x180628b7a: and r13, rcx
    r13 = v22672;

    // 0x180628b7d: mov rax, qword ptr [rbp - 0xb8]
    rax = v11883;

    // 0x180628b90: mov rax, r12
    rax = v22461;

    // 0x180628bc8: mov rax, rdx
    rax = v22477;

    // 0x180628bd8: add rax, qword ptr [rbp - 0x28]
    rax = v22786;

    // 0x180628bdc: adc r13, qword ptr [rbp - 0xe0]
    r13 = v22803;

    // 0x180628be3: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5837;

    // 0x180628bea: imul r13, rcx
    r13 = v22819;

    // 0x180628bee: imul rax, rcx
    rax = v22811;

    // 0x180628bf2: add rbx, rax
    rbx = v22833;

    // 0x180628bf5: adc r10, r13
    r10 = v22829;

    // 0x180628bfe: mov rax, qword ptr [rbp - 0x238]
    rax = v8480;

    // 0x180628c0d: add rsi, rbx
    rsi = v22837;

    // 0x180628c10: adc r9, r10
    r9 = v22845;

    // 0x180628c2b: mov rcx, qword ptr [rbp - 0x278]
    rcx = v4003;

    // 0x180628c35: mov r9, qword ptr [rbp - 0x120]
    r9 = v5597;

    // 0x180628c3c: imul rax, r9
    rax = v22921;

    // 0x180628c5b: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v3028;

    // 0x180628c62: mov rcx, rdi
    rcx = v22963;

    // 0x180628c75: imul rdx, qword ptr [rbp - 0x1a8]
    rdx = v22977;

    // 0x180628cac: add rax, rsi
    rax = v23029;

    // 0x180628cc0: add rax, qword ptr [rbp - 0x260]
    rax = t220;

    // 0x180628cc7: imul rax, qword ptr [rbp - 0x1b0]
    rax = t221;

    // 0x180628ccf: mov rdx, qword ptr [rbp - 0x280]
    rdx = v3093;

    // 0x180628cd6: mov rsi, rdi
    rsi = v22963;

    // 0x180628ce9: add rcx, rax
    rcx = t222;

    // 0x180628cfd: mov rsi, qword ptr [rbp - 0x180]
    rsi = v8769;

    // 0x180628d04: imul rax, rsi
    rax = t223;

    // 0x180628d19: imul rcx, rsi
    rcx = t224;

    // 0x180628d1d: add r8, rcx
    r8 = t225;

    // 0x180628d20: imul r8, r9
    r8 = v23133;

    // 0x180628d24: sub rcx, r8
    rcx = t226;

    // 0x180628d27: mov rsi, rcx
    rsi = v23145;

    // 0x180628d34: add rcx, rsi
    rcx = t227;

    // 0x180628d3f: add rax, rdx
    rax = t228;

    // 0x180628d42: add rax, r8
    rax = t229;

    // 0x180628d45: add rax, rcx
    rax = v23177;

    // 0x180628d52: add rcx, rax
    rcx = t230;

    // 0x180628d55: add rcx, qword ptr [rbp - 0x10]
    rcx = t231;

    // 0x180628d59: mov r12, r11
    r12 = v21976;

    // 0x180628d63: pop rbp
    rbp = v2057;

    // 0x1806251a6: mov rbp, rsp
    rbp = v23226;

    // 0x1806251a9: sub rsp, 0x290
    rsp = 0x7fff001feba0;

    // 0x1806251b0: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v23037;

    // 0x1806251e3: mov r13d, ecx
    r13 = 0x0;

    // 0x1806251f6: setb r14b
    r14 = 0x1;

    // 0x180625215: mov r15, qword ptr [r12 + 0xc0]
    r15 = v22067;

    // 0x18062523d: mov rax, rsi
    rax = v23248;

    // 0x18062524a: mov r8, r15
    r8 = v23348;

    // 0x18062524d: imul r8, rcx
    r8 = t232;

    // 0x180625251: lea rcx, [rbp - 0x290]
    rcx = 0x7fff001feba0;

    // 0x180625258: add r8, rcx
    r8 = t233;

    // 0x18062525b: mov rsi, r8
    rsi = v23387;

    // 0x18062525e: sub rsi, rdx
    rsi = t234;

    // 0x18062526b: add rdi, rsi
    rdi = t235;

    // 0x18062527c: imul r9, r15
    r9 = t236;

    // 0x180625283: movzx r10d, bl
    r10 = 0x0;

    // 0x18062528b: add rdx, r9
    rdx = t237;

    // 0x18062528e: add rdx, rdi
    rdx = v23436;

    // 0x1806252a8: add rdi, rsi
    rdi = 0x0;

    // 0x1806252ab: mov rsi, qword ptr [r12]
    rsi = v21957;

    // 0x1806252b6: mov rsi, qword ptr [r12 + 8]
    rsi = v21989;

    // 0x1806252c2: mov rsi, qword ptr [r12 + 0x18]
    rsi = v22002;

    // 0x1806252cb: mov rsi, qword ptr [r12 + 0x20]
    rsi = v22015;

    // 0x1806252d7: mov rsi, qword ptr [r12 + 0x38]
    rsi = v22028;

    // 0x1806252e3: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1806252ef: mov rsi, qword ptr [r12 + 0x78]
    rsi = v22041;

    // 0x1806252f8: mov rsi, qword ptr [r12 + 0x80]
    rsi = v22054;

    // 0x180625307: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v22080;

    // 0x180625316: mov rbx, qword ptr [r12 + 0x120]
    rbx = v22093;

    // 0x18062531e: mov rsi, qword ptr [r12 + 0x140]
    rsi = v22106;

    // 0x18062532d: mov rsi, qword ptr [r12 + 0x148]
    rsi = v22119;

    // 0x18062533c: mov rsi, qword ptr [r12 + 0x170]
    rsi = v21782;

    // 0x1803f075b: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x7;
    *(uint64_t*)0x7fff001fee38 = 0x1803f0760;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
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
    *(uint8_t*)0x7fff001fee7f = t245;
    *(uint8_t*)0x7fff001fee7e = t246;
    *(uint8_t*)0x7fff001fee7d = t247;
    *(uint8_t*)0x7fff001fee7c = t248;
    *(uint8_t*)0x7fff001fee7b = t249;
    *(uint8_t*)0x7fff001fee7a = t250;
    *(uint8_t*)0x7fff001fee79 = t251;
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
    *(uint8_t*)0x7fff001fee27 = t252;
    *(uint8_t*)0x7fff001fee26 = t253;
    *(uint8_t*)0x7fff001fee25 = t254;
    *(uint8_t*)0x7fff001fee24 = t255;
    *(uint8_t*)0x7fff001fee23 = t256;
    *(uint8_t*)0x7fff001fee22 = t257;
    *(uint8_t*)0x7fff001fee21 = t258;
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
    *(uint8_t*)0x7fff001feebf = t259;
    *(uint8_t*)0x7fff001feebe = t260;
    *(uint8_t*)0x7fff001feebd = t261;
    *(uint8_t*)0x7fff001feebc = t262;
    *(uint8_t*)0x7fff001feebb = t263;
    *(uint8_t*)0x7fff001feeba = t264;
    *(uint8_t*)0x7fff001feeb9 = t265;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t266;
    *(uint8_t*)0x7fff001feec6 = t267;
    *(uint8_t*)0x7fff001feec5 = t268;
    *(uint8_t*)0x7fff001feec4 = t269;
    *(uint8_t*)0x7fff001feec3 = t270;
    *(uint8_t*)0x7fff001feec2 = t271;
    *(uint8_t*)0x7fff001feec1 = t272;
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
    *(uint8_t*)0x7fff001feee7 = t273;
    *(uint8_t*)0x7fff001feee6 = t274;
    *(uint8_t*)0x7fff001feee5 = t275;
    *(uint8_t*)0x7fff001feee4 = t276;
    *(uint8_t*)0x7fff001feee3 = t277;
    *(uint8_t*)0x7fff001feee2 = t278;
    *(uint8_t*)0x7fff001feee1 = t279;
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
    *(uint8_t*)0x7fff001feeff = t280;
    *(uint8_t*)0x7fff001feefe = t281;
    *(uint8_t*)0x7fff001feefd = t282;
    *(uint8_t*)0x7fff001feefc = t283;
    *(uint8_t*)0x7fff001feefb = t284;
    *(uint8_t*)0x7fff001feefa = t285;
    *(uint8_t*)0x7fff001feef9 = t286;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t287;
    *(uint8_t*)0x7fff001fef0e = t288;
    *(uint8_t*)0x7fff001fef0d = t289;
    *(uint8_t*)0x7fff001fef0c = t290;
    *(uint8_t*)0x7fff001fef0b = t291;
    *(uint8_t*)0x7fff001fef0a = t292;
    *(uint8_t*)0x7fff001fef09 = t293;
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
    *(uint8_t*)0x7fff001fef37 = t294;
    *(uint8_t*)0x7fff001fef36 = t295;
    *(uint8_t*)0x7fff001fef35 = t296;
    *(uint8_t*)0x7fff001fef34 = t297;
    *(uint8_t*)0x7fff001fef33 = t298;
    *(uint8_t*)0x7fff001fef32 = t299;
    *(uint8_t*)0x7fff001fef31 = t300;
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
    *(uint8_t*)0x7fff001fef67 = t301;
    *(uint8_t*)0x7fff001fef66 = t302;
    *(uint8_t*)0x7fff001fef65 = t303;
    *(uint8_t*)0x7fff001fef64 = t304;
    *(uint8_t*)0x7fff001fef63 = t305;
    *(uint8_t*)0x7fff001fef62 = t306;
    *(uint8_t*)0x7fff001fef61 = t307;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t308;
    *(uint8_t*)0x7fff001fef7e = t309;
    *(uint8_t*)0x7fff001fef7d = t310;
    *(uint8_t*)0x7fff001fef7c = t311;
    *(uint8_t*)0x7fff001fef7b = t312;
    *(uint8_t*)0x7fff001fef7a = t313;
    *(uint8_t*)0x7fff001fef79 = t314;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t315;
    *(uint8_t*)0x7fff001fefbe = t316;
    *(uint8_t*)0x7fff001fefbd = t317;
    *(uint8_t*)0x7fff001fefbc = t318;
    *(uint8_t*)0x7fff001fefbb = t319;
    *(uint8_t*)0x7fff001fefba = t320;
    *(uint8_t*)0x7fff001fefb9 = t321;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803f076a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801bbffe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801bc00c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801bc021: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1806251a5: push rbp
    *(uint8_t*)0x7fff001fee37 = t315;
    *(uint8_t*)0x7fff001fee36 = t316;
    *(uint8_t*)0x7fff001fee35 = t317;
    *(uint8_t*)0x7fff001fee34 = t318;
    *(uint8_t*)0x7fff001fee33 = t319;
    *(uint8_t*)0x7fff001fee32 = t320;
    *(uint8_t*)0x7fff001fee31 = t321;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806251c4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x92fad87418cc4b4c;

    // 0x1806251ca: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v2824;

    // 0x1806251dd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xda05774da7bdac36;

    // 0x1806251f3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x183663e9f6ea7f57;

    // 0x180625206: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x183663e9f6ea7f58;

    // 0x180625227: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x92fad87418cc4b4b;

    // 0x1806252af: mov qword ptr [rbp - 0x1b8], rsi
    *(uint64_t*)0x7fff001fec78 = v3028;

    // 0x1806252bb: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t322;
    *(uint8_t*)0x7fff001fecae = t323;
    *(uint8_t*)0x7fff001fecad = t324;
    *(uint8_t*)0x7fff001fecac = t325;
    *(uint8_t*)0x7fff001fecab = t326;
    *(uint8_t*)0x7fff001fecaa = t327;
    *(uint8_t*)0x7fff001feca9 = t328;
    *(uint64_t*)0x7fff001feca8 = v3041;

    // 0x1806252c7: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3054;

    // 0x1806252d0: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v3067;

    // 0x1806252dc: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t329;
    *(uint8_t*)0x7fff001fedae = t330;
    *(uint8_t*)0x7fff001fedad = t331;
    *(uint8_t*)0x7fff001fedac = t332;
    *(uint8_t*)0x7fff001fedab = t333;
    *(uint8_t*)0x7fff001fedaa = t334;
    *(uint8_t*)0x7fff001feda9 = t335;
    *(uint64_t*)0x7fff001feda8 = v3080;

    // 0x1806252e8: mov qword ptr [rbp - 0x280], rsi
    *(uint64_t*)0x7fff001febb0 = v3093;

    // 0x1806252f4: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t336;
    *(uint8_t*)0x7fff001fee06 = t337;
    *(uint8_t*)0x7fff001fee05 = t338;
    *(uint8_t*)0x7fff001fee04 = t339;
    *(uint8_t*)0x7fff001fee03 = t340;
    *(uint8_t*)0x7fff001fee02 = t341;
    *(uint8_t*)0x7fff001fee01 = t342;
    *(uint64_t*)0x7fff001fee00 = v3106;

    // 0x180625300: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t343;
    *(uint8_t*)0x7fff001feda6 = t344;
    *(uint8_t*)0x7fff001feda5 = t345;
    *(uint8_t*)0x7fff001feda4 = t346;
    *(uint8_t*)0x7fff001feda3 = t347;
    *(uint8_t*)0x7fff001feda2 = t348;
    *(uint8_t*)0x7fff001feda1 = t349;
    *(uint64_t*)0x7fff001feda0 = v3119;

    // 0x18062530f: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t350;
    *(uint8_t*)0x7fff001fecee = t351;
    *(uint8_t*)0x7fff001feced = t352;
    *(uint8_t*)0x7fff001fecec = t353;
    *(uint8_t*)0x7fff001feceb = t354;
    *(uint8_t*)0x7fff001fecea = t355;
    *(uint8_t*)0x7fff001fece9 = t356;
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
    *(uint8_t*)0x7fff001feba7 = 0x8d;
    *(uint8_t*)0x7fff001feba6 = 0x94;
    *(uint8_t*)0x7fff001feba5 = 0xd2;
    *(uint8_t*)0x7fff001feba4 = 0xf5;
    *(uint8_t*)0x7fff001feba3 = 0x3b;
    *(uint8_t*)0x7fff001feba2 = 0x7d;
    *(uint8_t*)0x7fff001feba1 = 0xbb;
    *(uint64_t*)0x7fff001feba0 = v3020;

    // 0x180625404: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t357;
    *(uint8_t*)0x7fff001fee26 = t358;
    *(uint8_t*)0x7fff001fee25 = t359;
    *(uint8_t*)0x7fff001fee24 = t360;
    *(uint8_t*)0x7fff001fee23 = t361;
    *(uint8_t*)0x7fff001fee22 = t362;
    *(uint8_t*)0x7fff001fee21 = t363;
    *(uint64_t*)0x7fff001fee20 = v3145;

    // 0x18062544a: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xb0;
    *(uint8_t*)0x7fff001fecde = 0xc3;
    *(uint8_t*)0x7fff001fecdd = 0x1f;
    *(uint8_t*)0x7fff001fecdc = 0xac;
    *(uint8_t*)0x7fff001fecdb = 0x39;
    *(uint8_t*)0x7fff001fecda = 0x89;
    *(uint8_t*)0x7fff001fecd9 = 0xe0;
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
    *(bytes<0>*)<sym> = t364;

    // 0x1806255f0: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3973;

    // 0x180625602: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3988;

    // 0x180625617: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x8d;
    *(uint8_t*)0x7fff001febbe = 0x94;
    *(uint8_t*)0x7fff001febbd = 0xd2;
    *(uint8_t*)0x7fff001febbc = 0xf5;
    *(uint8_t*)0x7fff001febbb = 0x3b;
    *(uint8_t*)0x7fff001febba = 0x7d;
    *(uint8_t*)0x7fff001febb9 = 0xbb;
    *(uint64_t*)0x7fff001febb8 = v4003;

    // 0x18062565a: and r14d, ebx
    *(bytes<0>*)<sym> = t365;

    // 0x1806256a7: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v4146;

    // 0x1806256cf: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t366;
    *(uint8_t*)0x7fff001fed26 = t367;
    *(uint8_t*)0x7fff001fed25 = t368;
    *(uint8_t*)0x7fff001fed24 = t369;
    *(uint8_t*)0x7fff001fed23 = t370;
    *(uint8_t*)0x7fff001fed22 = t371;
    *(uint8_t*)0x7fff001fed21 = t372;
    *(uint64_t*)0x7fff001fed20 = v4187;

    // 0x180625725: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t373;
    *(uint8_t*)0x7fff001fed2e = t374;
    *(uint8_t*)0x7fff001fed2d = t375;
    *(uint8_t*)0x7fff001fed2c = t376;
    *(uint8_t*)0x7fff001fed2b = t377;
    *(uint8_t*)0x7fff001fed2a = t378;
    *(uint8_t*)0x7fff001fed29 = t379;
    *(uint64_t*)0x7fff001fed28 = v4275;

    // 0x180625770: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t380;
    *(uint8_t*)0x7fff001fedde = t381;
    *(uint8_t*)0x7fff001feddd = t382;
    *(uint8_t*)0x7fff001feddc = t383;
    *(uint8_t*)0x7fff001feddb = t384;
    *(uint8_t*)0x7fff001fedda = t385;
    *(uint8_t*)0x7fff001fedd9 = t386;
    *(uint64_t*)0x7fff001fedd8 = v4359;

    // 0x1806257b6: mov qword ptr [rbp - 0x260], r9
    *(uint8_t*)0x7fff001febd7 = t387;
    *(uint8_t*)0x7fff001febd6 = t388;
    *(uint8_t*)0x7fff001febd5 = t389;
    *(uint8_t*)0x7fff001febd4 = t390;
    *(uint8_t*)0x7fff001febd3 = t391;
    *(uint8_t*)0x7fff001febd2 = t392;
    *(uint8_t*)0x7fff001febd1 = t393;
    *(uint64_t*)0x7fff001febd0 = v4436;

    // 0x1806257d3: mov eax, r10d
    *(bytes<0>*)<sym> = t394;

    // 0x1806257dc: movzx eax, al
    *(bytes<0>*)<sym> = t395;
    *(bytes<0>*)<sym> = t396;

    // 0x1806257df: and eax, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x1806257e1: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t398;
    *(uint8_t*)0x7fff001fec86 = t399;
    *(uint8_t*)0x7fff001fec85 = t400;
    *(uint8_t*)0x7fff001fec84 = t401;
    *(uint8_t*)0x7fff001fec83 = t402;
    *(uint8_t*)0x7fff001fec82 = t403;
    *(uint8_t*)0x7fff001fec81 = t404;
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
    *(bytes<0>*)<sym> = 0xea928a0089d6107f;

    // 0x18062588c: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v4702;

    // 0x1806258cf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4a3c6d075eadf0ac;

    // 0x1806258e7: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4719;

    // 0x180625922: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9baca37dc0ffdfb4;

    // 0x18062592b: mov dword ptr [rbp - 0x100], edx
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180625960: mov qword ptr [rbp - 0x250], rdi
    *(uint8_t*)0x7fff001febe7 = 0xe3;
    *(uint8_t*)0x7fff001febe6 = 0xbc;
    *(uint8_t*)0x7fff001febe5 = 0x3a;
    *(uint8_t*)0x7fff001febe4 = 0xab;
    *(uint8_t*)0x7fff001febe3 = 0xa6;
    *(uint8_t*)0x7fff001febe2 = 0xcb;
    *(uint8_t*)0x7fff001febe1 = 0xb2;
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
    *(bytes<0>*)<sym> = t405;

    // 0x180625a66: cmp rbx, rcx
    *(bytes<0>*)<sym> = t406;

    // 0x180625aad: cmp rbx, rcx
    *(bytes<0>*)<sym> = t407;

    // 0x180625b14: movzx eax, r14b
    *(bytes<0>*)<sym> = t408;
    *(bytes<0>*)<sym> = t409;

    // 0x180625b22: mov qword ptr [rbp - 0x248], r13
    *(uint8_t*)0x7fff001febef = t410;
    *(uint8_t*)0x7fff001febee = t411;
    *(uint8_t*)0x7fff001febed = t412;
    *(uint8_t*)0x7fff001febec = t413;
    *(uint8_t*)0x7fff001febeb = t414;
    *(uint8_t*)0x7fff001febea = t415;
    *(uint8_t*)0x7fff001febe9 = t416;
    *(uint64_t*)0x7fff001febe8 = v5493;

    // 0x180625b77: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5563;

    // 0x180625b90: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5597;

    // 0x180625b97: movzx ecx, dl
    *(bytes<0>*)<sym> = t417;
    *(bytes<0>*)<sym> = t418;

    // 0x180625ba0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t419;
    *(uint8_t*)0x7fff001fedde = t420;
    *(uint8_t*)0x7fff001feddd = t421;
    *(uint8_t*)0x7fff001feddc = t422;
    *(uint8_t*)0x7fff001feddb = t423;
    *(uint8_t*)0x7fff001fedda = t424;
    *(uint8_t*)0x7fff001fedd9 = t425;
    *(uint64_t*)0x7fff001fedd8 = v5626;

    // 0x180625bab: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = t426;
    *(uint8_t*)0x7fff001fecae = t427;
    *(uint8_t*)0x7fff001fecad = t428;
    *(uint8_t*)0x7fff001fecac = t429;
    *(uint8_t*)0x7fff001fecab = t430;
    *(uint8_t*)0x7fff001fecaa = t431;
    *(uint8_t*)0x7fff001feca9 = t432;
    *(uint64_t*)0x7fff001feca8 = v5648;

    // 0x180625bc0: movzx eax, al
    *(bytes<0>*)<sym> = t433;
    *(bytes<0>*)<sym> = t434;

    // 0x180625bca: and eax, edx
    *(bytes<0>*)<sym> = t435;

    // 0x180625bce: or edx, eax
    *(bytes<0>*)<sym> = t436;

    // 0x180625bd6: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t437;
    *(uint8_t*)0x7fff001fed56 = t438;
    *(uint8_t*)0x7fff001fed55 = t439;
    *(uint8_t*)0x7fff001fed54 = t440;
    *(uint8_t*)0x7fff001fed53 = t441;
    *(uint8_t*)0x7fff001fed52 = t442;
    *(uint8_t*)0x7fff001fed51 = t443;
    *(uint64_t*)0x7fff001fed50 = v5714;

    // 0x180625c42: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5837;

    // 0x180625c67: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v5865;

    // 0x180625c78: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v5893;

    // 0x180625c82: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5912;

    // 0x180625c89: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v5931;

    // 0x180625cbc: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625cc3: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625cce: mov r11d, r14d
    *(bytes<0>*)<sym> = t444;

    // 0x180625cf1: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625cf7: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625d05: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625d8c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625dce: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625e14: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625e1a: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6489;

    // 0x180625e4a: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625e51: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625e82: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625e89: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625e95: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625fa3: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7063;

    // 0x180625fde: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625fe4: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626010: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626017: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626025: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626135: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7635;

    // 0x18062616c: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626175: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806261a3: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806261aa: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806261b6: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18062623d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18062627f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806262c5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806262cb: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v8226;

    // 0x1806262e5: mov qword ptr [rbp - 0x240], r9
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0xff;
    *(uint8_t*)0x7fff001febf2 = 0xff;
    *(uint8_t*)0x7fff001febf1 = 0xff;
    *(uint64_t*)0x7fff001febf0 = v8264;

    // 0x180626373: movzx esi, dl
    *(bytes<0>*)<sym> = t445;
    *(bytes<0>*)<sym> = t446;

    // 0x180626379: or esi, edx
    *(bytes<0>*)<sym> = t447;

    // 0x1806263a0: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x54;
    *(uint8_t*)0x7fff001fed1e = 0x49;
    *(uint8_t*)0x7fff001fed1d = 0x63;
    *(uint8_t*)0x7fff001fed1c = 0xb;
    *(uint8_t*)0x7fff001fed1b = 0x85;
    *(uint8_t*)0x7fff001fed1a = 0x93;
    *(uint8_t*)0x7fff001fed19 = 0x1c;
    *(uint64_t*)0x7fff001fed18 = v8482;

    // 0x1806263aa: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x6d;
    *(uint8_t*)0x7fff001fed26 = 0x87;
    *(uint8_t*)0x7fff001fed25 = 0xd3;
    *(uint8_t*)0x7fff001fed24 = 0x77;
    *(uint8_t*)0x7fff001fed23 = 0xe6;
    *(uint8_t*)0x7fff001fed22 = 0xae;
    *(uint8_t*)0x7fff001fed21 = 0xcb;
    *(uint64_t*)0x7fff001fed20 = v8501;

    // 0x1806263ed: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = t448;
    *(uint8_t*)0x7fff001fec06 = t449;
    *(uint8_t*)0x7fff001fec05 = t450;
    *(uint8_t*)0x7fff001fec04 = t451;
    *(uint8_t*)0x7fff001fec03 = t452;
    *(uint8_t*)0x7fff001fec02 = t453;
    *(uint8_t*)0x7fff001fec01 = t454;
    *(uint64_t*)0x7fff001fec00 = v8566;

    // 0x180626482: mov qword ptr [rbp - 0x228], r8
    *(uint8_t*)0x7fff001fec0f = t455;
    *(uint8_t*)0x7fff001fec0e = t456;
    *(uint8_t*)0x7fff001fec0d = t457;
    *(uint8_t*)0x7fff001fec0c = t458;
    *(uint8_t*)0x7fff001fec0b = t459;
    *(uint8_t*)0x7fff001fec0a = t460;
    *(uint8_t*)0x7fff001fec09 = t461;
    *(uint64_t*)0x7fff001fec08 = v8711;

    // 0x1806264a4: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t462;
    *(uint8_t*)0x7fff001fec16 = t463;
    *(uint8_t*)0x7fff001fec15 = t464;
    *(uint8_t*)0x7fff001fec14 = t465;
    *(uint8_t*)0x7fff001fec13 = t466;
    *(uint8_t*)0x7fff001fec12 = t467;
    *(uint8_t*)0x7fff001fec11 = t468;
    *(uint64_t*)0x7fff001fec10 = v8748;

    // 0x180626502: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = t469;
    *(uint8_t*)0x7fff001fec1e = t470;
    *(uint8_t*)0x7fff001fec1d = t471;
    *(uint8_t*)0x7fff001fec1c = t472;
    *(uint8_t*)0x7fff001fec1b = t473;
    *(uint8_t*)0x7fff001fec1a = t474;
    *(uint8_t*)0x7fff001fec19 = t475;
    *(uint64_t*)0x7fff001fec18 = v8846;

    // 0x18062651b: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t476;
    *(uint8_t*)0x7fff001fecee = t477;
    *(uint8_t*)0x7fff001feced = t478;
    *(uint8_t*)0x7fff001fecec = t479;
    *(uint8_t*)0x7fff001feceb = t480;
    *(uint8_t*)0x7fff001fecea = t481;
    *(uint8_t*)0x7fff001fece9 = t482;
    *(uint64_t*)0x7fff001fece8 = v8881;

    // 0x180626538: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t483;
    *(uint8_t*)0x7fff001fecb6 = t484;
    *(uint8_t*)0x7fff001fecb5 = t485;
    *(uint8_t*)0x7fff001fecb4 = t486;
    *(uint8_t*)0x7fff001fecb3 = t487;
    *(uint8_t*)0x7fff001fecb2 = t488;
    *(uint8_t*)0x7fff001fecb1 = t489;
    *(uint64_t*)0x7fff001fecb0 = v8769;

    // 0x180626553: mov qword ptr [rbp - 0x210], r9
    *(uint8_t*)0x7fff001fec27 = t490;
    *(uint8_t*)0x7fff001fec26 = t491;
    *(uint8_t*)0x7fff001fec25 = t492;
    *(uint8_t*)0x7fff001fec24 = t493;
    *(uint8_t*)0x7fff001fec23 = t494;
    *(uint8_t*)0x7fff001fec22 = t495;
    *(uint8_t*)0x7fff001fec21 = t496;
    *(uint64_t*)0x7fff001fec20 = v8966;

    // 0x180626634: mov qword ptr [rbp - 0x238], r14
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v8480;

    // 0x180626646: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v9215;

    // 0x180626650: mov qword ptr [rbp - 0x200], r12
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v9234;

    // 0x180626681: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v9269;

    // 0x18062668b: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v9284;

    // 0x180626695: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v9303;

    // 0x1806266b1: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1806266ca: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1806266ea: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v9411;

    // 0x1806266ff: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v9440;

    // 0x180626710: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626716: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626735: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180626745: mov dword ptr [rbp - 0xb0], r9d
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18062675a: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626761: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18062676f: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18062687b: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9991;

    // 0x180626889: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v10006;

    // 0x18062689b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10035;

    // 0x1806268b4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10087;

    // 0x1806268c6: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v10116;

    // 0x1806268d8: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806268df: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626905: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v10235;

    // 0x18062691a: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10264;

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
    *(uint64_t*)0x7fff001fed30 = v10715;

    // 0x180626a7f: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v10735;

    // 0x180626a89: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v10686;

    // 0x180626aad: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v10697;

    // 0x180626abd: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9344;

    // 0x180626ac4: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v9326;

    // 0x180626acc: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626ad6: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626b0a: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626b12: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626b1c: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626ba4: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v11218;

    // 0x180626be7: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v11296;

    // 0x180626c27: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v11372;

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
    *(uint64_t*)0x7fff001fed78 = v11883;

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
    *(uint64_t*)0x7fff001fedf0 = v12405;

    // 0x180626f12: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v12427;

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
    *(uint64_t*)0x7fff001fed40 = v12872;

    // 0x180627081: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v12948;

    // 0x18062709f: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v12986;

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
    *(uint64_t*)0x7fff001fed38 = v13421;

    // 0x180627204: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v13497;

    // 0x180627222: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13535;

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
    *(uint64_t*)0x7fff001fedf8 = v14098;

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
    *(uint64_t*)0x7fff001fec50 = v14538;

    // 0x180627515: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v14614;

    // 0x180627533: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v14652;

    // 0x180627576: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627580: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806275ae: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806275b5: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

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
    *(uint64_t*)0x7fff001fed88 = v15234;

    // 0x180627704: mov dword ptr [rbp - 0x140], eax
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x180627746: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18062774d: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627775: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v15463;

    // 0x180627787: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v15492;

    // 0x180627795: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806277a7: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806277ad: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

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
    *(uint64_t*)0x7fff001fed80 = v15906;

    // 0x18062790b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627915: cmp r11b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627946: cmp r9b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627953: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627961: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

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
    *(uint64_t*)0x7fff001fed90 = v16498;

    // 0x180627ab0: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627aba: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627aeb: cmp r8b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627af8: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627b06: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627bbb: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v16939;

    // 0x180627bfb: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v17015;

    // 0x180627c19: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v17053;

    // 0x180627c2d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x9e;
    *(uint8_t*)0x7fff001fed76 = 0x4a;
    *(uint8_t*)0x7fff001fed75 = 0xf4;
    *(uint8_t*)0x7fff001fed74 = 0x3c;
    *(uint64_t*)0x7fff001fed70 = v17080;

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
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627f65: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627f8f: cmp r9b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627f95: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627fa3: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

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
    *(uint64_t*)0x7fff001feda0 = v18670;

    // 0x1806280ee: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x9c;
    *(uint8_t*)0x7fff001fedba = 0x8a;
    *(uint8_t*)0x7fff001fedb9 = 0xa6;
    *(uint64_t*)0x7fff001fedb8 = v18694;

    // 0x1806280fc: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x9c;
    *(uint8_t*)0x7fff001fedca = 0x8a;
    *(uint8_t*)0x7fff001fedc9 = 0xa6;
    *(uint64_t*)0x7fff001fedc8 = v18740;

    // 0x18062810f: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x39;
    *(uint8_t*)0x7fff001fed4e = 0x15;
    *(uint8_t*)0x7fff001fed4d = 0x4c;
    *(uint32_t*)0x7fff001fed4c = 0x39154c02;

    // 0x180628118: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v18701;

    // 0x180628132: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v18812;

    // 0x18062816b: mov dword ptr [rbp - 4], ebx
    *(uint8_t*)0x7fff001fee2f = 0x9c;
    *(uint8_t*)0x7fff001fee2e = 0x8a;
    *(uint8_t*)0x7fff001fee2d = 0xa6;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint32_t*)0x7fff001fee2c = 0x9c8aa601;

    // 0x1806281b7: mov dword ptr [rbp - 0x88], r13d
    *(uint32_t*)0x7fff001feda8 = 0x9c8aa601;

    // 0x1806281c5: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v18954;

    // 0x1806281fd: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x43;
    *(uint8_t*)0x7fff001fecf2 = 0xe0;
    *(uint8_t*)0x7fff001fecf1 = 0xa0;
    *(uint64_t*)0x7fff001fecf0 = v18956;

    // 0x18062822f: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v18796;

    // 0x18062824b: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0xc7;
    *(uint8_t*)0x7fff001fed42 = 0xad;
    *(uint8_t*)0x7fff001fed41 = 0x8c;
    *(uint64_t*)0x7fff001fed40 = v19222;

    // 0x180628266: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v19151;

    // 0x1806282bb: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0xc7;
    *(uint8_t*)0x7fff001fedb2 = 0xad;
    *(uint8_t*)0x7fff001fedb1 = 0x8c;
    *(uint64_t*)0x7fff001fedb0 = v19417;

    // 0x1806282ed: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v19518;

    // 0x180628369: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x8f;
    *(uint8_t*)0x7fff001fecba = 0x36;
    *(uint8_t*)0x7fff001fecb9 = 0x92;
    *(uint64_t*)0x7fff001fecb8 = v19671;

    // 0x180628390: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v19724;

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
    *(uint64_t*)0x7fff001fed38 = v20167;

    // 0x1806284a2: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v20211;

    // 0x1806284ac: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v20229;

    // 0x1806284c0: mov dword ptr [rbp - 0x160], edx
    *(uint8_t*)0x7fff001fecd3 = 0x1a;
    *(uint8_t*)0x7fff001fecd2 = 0xa8;
    *(uint8_t*)0x7fff001fecd1 = 0x16;
    *(uint32_t*)0x7fff001fecd0 = 0x1aa81609;

    // 0x1806285a6: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v20573;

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
    *(uint64_t*)0x7fff001fedd0 = v20843;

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
    *(uint64_t*)0x7fff001fee08 = v21896;

    // 0x18062892d: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v21917;

    // 0x180628954: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t497;
    *(uint8_t*)0x7fff001fee26 = t498;
    *(uint8_t*)0x7fff001fee25 = t499;
    *(uint8_t*)0x7fff001fee24 = t500;
    *(uint8_t*)0x7fff001fee23 = t501;
    *(uint8_t*)0x7fff001fee22 = t502;
    *(uint8_t*)0x7fff001fee21 = t503;
    *(uint64_t*)0x7fff001fee20 = v21957;

    // 0x18062895f: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = t497;
    *(uint8_t*)0x7fff001fee46 = t498;
    *(uint8_t*)0x7fff001fee45 = t499;
    *(uint8_t*)0x7fff001fee44 = t500;
    *(uint8_t*)0x7fff001fee43 = t501;
    *(uint8_t*)0x7fff001fee42 = t502;
    *(uint8_t*)0x7fff001fee41 = t503;
    *(uint64_t*)0x7fff001fee40 = v21957;

    // 0x180628969: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t504;
    *(uint8_t*)0x7fff001fee4e = t505;
    *(uint8_t*)0x7fff001fee4d = t506;
    *(uint8_t*)0x7fff001fee4c = t507;
    *(uint8_t*)0x7fff001fee4b = t508;
    *(uint8_t*)0x7fff001fee4a = t509;
    *(uint8_t*)0x7fff001fee49 = t510;
    *(uint64_t*)0x7fff001fee48 = v21989;

    // 0x180628974: mov qword ptr [r11 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x54;
    *(uint8_t*)0x7fff001fee5e = 0x49;
    *(uint8_t*)0x7fff001fee5d = 0x63;
    *(uint8_t*)0x7fff001fee5c = 0xb;
    *(uint8_t*)0x7fff001fee5b = 0x85;
    *(uint8_t*)0x7fff001fee5a = 0x93;
    *(uint8_t*)0x7fff001fee59 = 0x1c;
    *(uint64_t*)0x7fff001fee58 = v22002;

    // 0x18062897f: mov qword ptr [r11 + 0x20], rax
    *(uint8_t*)0x7fff001fee67 = 0x6d;
    *(uint8_t*)0x7fff001fee66 = 0x87;
    *(uint8_t*)0x7fff001fee65 = 0xd3;
    *(uint8_t*)0x7fff001fee64 = 0x77;
    *(uint8_t*)0x7fff001fee63 = 0xe6;
    *(uint8_t*)0x7fff001fee62 = 0xae;
    *(uint8_t*)0x7fff001fee61 = 0xcb;
    *(uint64_t*)0x7fff001fee60 = v22015;

    // 0x18062898a: mov qword ptr [r11 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t511;
    *(uint8_t*)0x7fff001fee7e = t512;
    *(uint8_t*)0x7fff001fee7d = t513;
    *(uint8_t*)0x7fff001fee7c = t514;
    *(uint8_t*)0x7fff001fee7b = t515;
    *(uint8_t*)0x7fff001fee7a = t516;
    *(uint8_t*)0x7fff001fee79 = t517;
    *(uint64_t*)0x7fff001fee78 = v22028;

    // 0x180628995: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t518;
    *(uint8_t*)0x7fff001feebe = t519;
    *(uint8_t*)0x7fff001feebd = t520;
    *(uint8_t*)0x7fff001feebc = t521;
    *(uint8_t*)0x7fff001feebb = t522;
    *(uint8_t*)0x7fff001feeba = t523;
    *(uint8_t*)0x7fff001feeb9 = t524;
    *(uint64_t*)0x7fff001feeb8 = v22041;

    // 0x1806289a0: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t525;
    *(uint8_t*)0x7fff001feec6 = t526;
    *(uint8_t*)0x7fff001feec5 = t527;
    *(uint8_t*)0x7fff001feec4 = t528;
    *(uint8_t*)0x7fff001feec3 = t529;
    *(uint8_t*)0x7fff001feec2 = t530;
    *(uint8_t*)0x7fff001feec1 = t531;
    *(uint64_t*)0x7fff001feec0 = v22054;

    // 0x1806289ae: mov qword ptr [r11 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t532;
    *(uint8_t*)0x7fff001fef06 = t533;
    *(uint8_t*)0x7fff001fef05 = t534;
    *(uint8_t*)0x7fff001fef04 = t535;
    *(uint8_t*)0x7fff001fef03 = t536;
    *(uint8_t*)0x7fff001fef02 = t537;
    *(uint8_t*)0x7fff001fef01 = t538;
    *(uint64_t*)0x7fff001fef00 = v22067;

    // 0x1806289bc: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t539;
    *(uint8_t*)0x7fff001fef36 = t540;
    *(uint8_t*)0x7fff001fef35 = t541;
    *(uint8_t*)0x7fff001fef34 = t542;
    *(uint8_t*)0x7fff001fef33 = t543;
    *(uint8_t*)0x7fff001fef32 = t544;
    *(uint8_t*)0x7fff001fef31 = t545;
    *(uint64_t*)0x7fff001fef30 = v22080;

    // 0x1806289ca: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t546;
    *(uint8_t*)0x7fff001fef66 = t547;
    *(uint8_t*)0x7fff001fef65 = t548;
    *(uint8_t*)0x7fff001fef64 = t549;
    *(uint8_t*)0x7fff001fef63 = t550;
    *(uint8_t*)0x7fff001fef62 = t551;
    *(uint8_t*)0x7fff001fef61 = t552;
    *(uint64_t*)0x7fff001fef60 = v22093;

    // 0x1806289d8: mov qword ptr [r11 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v22106;

    // 0x1806289e6: mov qword ptr [r11 + 0x148], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v22119;

    // 0x1806289ed: mov qword ptr [r11 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x74;
    *(uint8_t*)0x7fff001fefb6 = 0xdd;
    *(uint8_t*)0x7fff001fefb5 = 0x94;
    *(uint8_t*)0x7fff001fefb4 = 0x48;
    *(uint8_t*)0x7fff001fefb3 = 0x4a;
    *(uint8_t*)0x7fff001fefb2 = 0x88;
    *(uint8_t*)0x7fff001fefb1 = 0xaa;
    *(uint64_t*)0x7fff001fefb0 = v21782;

    // 0x180628b8d: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180628b9f: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180628c13: mov qword ptr [r11 + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = 0xf9;
    *(uint8_t*)0x7fff001fefc6 = 0x3e;
    *(uint8_t*)0x7fff001fefc5 = 0x99;
    *(uint8_t*)0x7fff001fefc4 = 0x80;
    *(uint8_t*)0x7fff001fefc3 = 0x67;
    *(uint8_t*)0x7fff001fefc2 = 0x7a;
    *(uint8_t*)0x7fff001fefc1 = 0x2;
    *(uint64_t*)0x7fff001fefc0 = v22879;

    // 0x180628c1a: mov qword ptr [r11 + 0x188], r9
    *(uint8_t*)0x7fff001fefcf = 0xbf;
    *(uint8_t*)0x7fff001fefce = 0x8f;
    *(uint8_t*)0x7fff001fefcd = 0x63;
    *(uint8_t*)0x7fff001fefcc = 0xd;
    *(uint8_t*)0x7fff001fefcb = 0x9f;
    *(uint8_t*)0x7fff001fefca = 0xc4;
    *(uint8_t*)0x7fff001fefc9 = 0x1a;
    *(uint64_t*)0x7fff001fefc8 = v22887;

    // 0x180628c43: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xca;
    *(uint8_t*)0x7fff001fefde = 0x17;
    *(uint8_t*)0x7fff001fefdd = 0x95;
    *(uint8_t*)0x7fff001fefdc = 0x77;
    *(uint8_t*)0x7fff001fefdb = 0x41;
    *(uint8_t*)0x7fff001fefda = 0x39;
    *(uint8_t*)0x7fff001fefd9 = 0x14;
    *(uint64_t*)0x7fff001fefd8 = v22935;

    // 0x180628caf: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x3d;
    *(uint8_t*)0x7fff001fefe6 = 0x56;
    *(uint8_t*)0x7fff001fefe5 = 0x32;
    *(uint8_t*)0x7fff001fefe4 = 0x9a;
    *(uint8_t*)0x7fff001fefe3 = 0xe5;
    *(uint8_t*)0x7fff001fefe2 = 0xb;
    *(uint8_t*)0x7fff001fefe1 = 0x3c;
    *(uint64_t*)0x7fff001fefe0 = v23037;

    // 0x180628cec: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t553;
    *(uint8_t*)0x7fff001fefee = t554;
    *(uint8_t*)0x7fff001fefed = t555;
    *(uint8_t*)0x7fff001fefec = t556;
    *(uint8_t*)0x7fff001fefeb = t557;
    *(uint8_t*)0x7fff001fefea = t558;
    *(uint8_t*)0x7fff001fefe9 = t559;
    *(uint64_t*)0x7fff001fefe8 = v23092;

    // 0x1806251a5: push rbp
    *(uint8_t*)0x7fff001fee37 = t560;
    *(uint8_t*)0x7fff001fee36 = t561;
    *(uint8_t*)0x7fff001fee35 = t562;
    *(uint8_t*)0x7fff001fee34 = t563;
    *(uint8_t*)0x7fff001fee33 = t564;
    *(uint8_t*)0x7fff001fee32 = t565;
    *(uint8_t*)0x7fff001fee31 = t566;
    *(uint64_t*)0x7fff001fee30 = v23221;

    // 0x1806251c4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1f8deb62c44da75e;

    // 0x1806251ca: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v23267;

    // 0x1806251dd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x66988a3c533f0848;

    // 0x1806251e6: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1806251f3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa4c976d8a26bdb69;

    // 0x180625206: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa4c976d8a26bdb6a;

    // 0x18062520f: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180625227: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1f8deb62c44da75d;

    // 0x1806252af: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t567;
    *(uint8_t*)0x7fff001fec7e = t568;
    *(uint8_t*)0x7fff001fec7d = t569;
    *(uint8_t*)0x7fff001fec7c = t570;
    *(uint8_t*)0x7fff001fec7b = t571;
    *(uint8_t*)0x7fff001fec7a = t572;
    *(uint8_t*)0x7fff001fec79 = t573;
    *(uint64_t*)0x7fff001fec78 = v23471;

    // 0x1806252bb: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t574;
    *(uint8_t*)0x7fff001fecae = t575;
    *(uint8_t*)0x7fff001fecad = t576;
    *(uint8_t*)0x7fff001fecac = t577;
    *(uint8_t*)0x7fff001fecab = t578;
    *(uint8_t*)0x7fff001fecaa = t579;
    *(uint8_t*)0x7fff001feca9 = t580;
    *(uint64_t*)0x7fff001feca8 = v23484;

    // 0x1806252c7: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x54;
    *(uint8_t*)0x7fff001fedc6 = 0x49;
    *(uint8_t*)0x7fff001fedc5 = 0x63;
    *(uint8_t*)0x7fff001fedc4 = 0xb;
    *(uint8_t*)0x7fff001fedc3 = 0x85;
    *(uint8_t*)0x7fff001fedc2 = 0x93;
    *(uint8_t*)0x7fff001fedc1 = 0x1c;
    *(uint64_t*)0x7fff001fedc0 = v23497;

    // 0x1806252d0: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x6d;
    *(uint8_t*)0x7fff001fed5e = 0x87;
    *(uint8_t*)0x7fff001fed5d = 0xd3;
    *(uint8_t*)0x7fff001fed5c = 0x77;
    *(uint8_t*)0x7fff001fed5b = 0xe6;
    *(uint8_t*)0x7fff001fed5a = 0xae;
    *(uint8_t*)0x7fff001fed59 = 0xcb;
    *(uint64_t*)0x7fff001fed58 = v23510;

    // 0x1806252dc: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t581;
    *(uint8_t*)0x7fff001fedae = t582;
    *(uint8_t*)0x7fff001fedad = t583;
    *(uint8_t*)0x7fff001fedac = t584;
    *(uint8_t*)0x7fff001fedab = t585;
    *(uint8_t*)0x7fff001fedaa = t586;
    *(uint8_t*)0x7fff001feda9 = t587;
    *(uint64_t*)0x7fff001feda8 = v23523;

    // 0x1806252e8: mov qword ptr [rbp - 0x280], rsi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x1;
    *(uint8_t*)0x7fff001febb3 = 0x7f;
    *(uint8_t*)0x7fff001febb2 = 0xff;
    *(uint8_t*)0x7fff001febb1 = 0xb6;
    *(uint64_t*)0x7fff001febb0 = v23536;

    // 0x1806252f4: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t588;
    *(uint8_t*)0x7fff001fee06 = t589;
    *(uint8_t*)0x7fff001fee05 = t590;
    *(uint8_t*)0x7fff001fee04 = t591;
    *(uint8_t*)0x7fff001fee03 = t592;
    *(uint8_t*)0x7fff001fee02 = t593;
    *(uint8_t*)0x7fff001fee01 = t594;
    *(uint64_t*)0x7fff001fee00 = v23549;

    // 0x180625300: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t595;
    *(uint8_t*)0x7fff001feda6 = t596;
    *(uint8_t*)0x7fff001feda5 = t597;
    *(uint8_t*)0x7fff001feda4 = t598;
    *(uint8_t*)0x7fff001feda3 = t599;
    *(uint8_t*)0x7fff001feda2 = t600;
    *(uint8_t*)0x7fff001feda1 = t601;
    *(uint64_t*)0x7fff001feda0 = v23562;

    // 0x18062530f: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t602;
    *(uint8_t*)0x7fff001fecee = t603;
    *(uint8_t*)0x7fff001feced = t604;
    *(uint8_t*)0x7fff001fecec = t605;
    *(uint8_t*)0x7fff001feceb = t606;
    *(uint8_t*)0x7fff001fecea = t607;
    *(uint8_t*)0x7fff001fece9 = t608;
    *(uint64_t*)0x7fff001fece8 = v23575;

    // 0x180625326: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v23590;

    // 0x180625335: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v23603;
```
