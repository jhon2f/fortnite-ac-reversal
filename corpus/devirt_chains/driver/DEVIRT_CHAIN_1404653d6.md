# Devirtualized pseudocode — chain driver_1404653d6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404653d6` |
| seed | `0x46f8f343ac8c220b` |
| insns_emulated | `1351` |
| expected_insns | `1155` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1222 |
| raw mem_writes | 1419 |
| stmts after lifting | 2641 |
| constant-only writes before fold | 1538 |
| constant-only writes after fold  | 1538 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 890 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x1
   r13 = 0x20c8436fbc449efc
   rsp = 0x7fff001fef20
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2877)
    t2 = zext<?>(v2884)
    t3 = zext<?>(v2887)
    t4 = zext<?>(v2895)
    t5 = (v2880 >> 0x1c)
    t6 = zext<?>(v2910)
    t7 = zext<?>(v2913)
    t8 = zext<?>(v2929)
    t9 = zext<?>(v2932)
   t10 = (v2933 << 0x1c)
   t11 = (v2896 | v2943)
   t12 = zext<?>(v2970)
   t13 = (v2882 >> 0x38)
   t14 = zext<?>(v2993)
   t15 = concat(extract<63:8>(v2994), (extract<7:0>(v2978) + zext<?>(v2987)))
   t16 = zext<?>(v3005)
   t17 = (v3006 << 0x38)
   t18 = (v2950 & v3015)
   t19 = (v3017 | v3008)
   t20 = (v3053 - v3024)
   t21 = (v3067 - v3024)
   t22 = zext<?>(v3276)
   t23 = zext<?>(v3281)
   t24 = concat(0x0, ((v3298 == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v3306)
   t26 = (v3309 << 0x1c)
   t27 = (v3282 | v3311)
   t28 = concat(extract<63:8>(v3307), ((v3330 == 1) ? 0x1 : 0x0))
   t29 = concat(0x0, (((v3298 == 1) ? 0x1 : 0x0) & ((v3330 == 1) ? 0x1 : 0x0)))
   t30 = concat(0x0, ((((v3298 == 1) ? 0x1 : 0x0) & ((v3330 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2978)))
   t31 = zext<?>(v3350)
   t32 = (v3351 << 0x38)
   t33 = (v3318 & v3015)
   t34 = (v3362 | v3353)
   t35 = (v3376 - v3369)
   t36 = (v3394 - v3369)
   t37 = zext<?>(v3437)
   t38 = zext<?>(v3442)
   t39 = concat(0x0, ((v3459 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3467)
   t41 = (v3470 << 0x1c)
   t42 = (v3443 | v3472)
   t43 = concat(extract<63:8>(v3468), ((v3491 == 1) ? 0x1 : 0x0))
   t44 = concat(0x0, (((v3459 == 1) ? 0x1 : 0x0) & ((v3491 == 1) ? 0x1 : 0x0)))
   t45 = concat(0x0, ((((v3459 == 1) ? 0x1 : 0x0) & ((v3491 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2978)))
   t46 = zext<?>(v3511)
   t47 = (v3512 << 0x38)
   t48 = (v3479 & v3360)
   t49 = (v3521 | v3514)
   t50 = (v3535 - v3528)
   t51 = (v3549 - v3528)
   t52 = zext<?>(v3619)
   t53 = zext<?>(v3624)
   t54 = concat(0x0, ((v3641 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v3649)
   t56 = (v3658 << 0x1c)
   t57 = (v3625 | v3660)
   t58 = concat(extract<63:8>(v3660), ((v3679 == 1) ? 0x1 : 0x0))
   t59 = concat(0x0, (((v3641 == 1) ? 0x1 : 0x0) & ((v3679 == 1) ? 0x1 : 0x0)))
   t60 = concat(0x0, ((((v3641 == 1) ? 0x1 : 0x0) & ((v3679 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2978)))
   t61 = zext<?>(v3699)
   t62 = (v3700 << 0x38)
   t63 = (v3667 & v3360)
   t64 = (v3709 | v3702)
   t65 = (v3723 - v3716)
   t66 = (v3739 - v3716)
   t67 = concat(v1135, v1133, v1131, v1129, v1127, v1125, v1123, v1121)
   t68 = (v3937 - v3737)
   t69 = (v3928 + v3939)
   t70 = (v3955 + v3947)
   t71 = (v4077 + v3939)
   t72 = (v4129 + v3939)
   t73 = (v4144 + v4136)
   t74 = (v4234 - v4220)
   t75 = (v4236 - v4184)
   t76 = (v4263 + v4273)
   t77 = (v4337 + v4329)
   t78 = zext<?>(v4398)
   t79 = zext<?>(v4401)
   t80 = zext<?>(v4409)
   t81 = zext<?>(v4418)
   t82 = zext<?>(v4423)
   t83 = zext<?>(v4431)
   t84 = zext<?>(v4440)
   t85 = zext<?>(v4449)
   t86 = zext<?>(v4458)
   t87 = (v4466 >> 0x1c)
   t88 = (v4396 >> 0x1b)
   t89 = zext<?>(v4493)
   t90 = concat(0x0, ((v4510 == 1) ? 0x1 : 0x0))
   t91 = concat(0x0, (((~(v4527) & ~(v4531)) == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4535)
   t93 = zext<?>(v4557)
   t94 = zext<?>(v4568)
   t95 = zext<?>(v4577)
   t96 = (v4578 << 0x1c)
   t97 = (v4459 | v4588)
   t98 = (v4604 & v4602)
   t99 = (v4595 >> 0x1b)
  t100 = (v4613 & v4602)
  t101 = zext<?>(v4629)
  t102 = zext<?>(v4644)
  t103 = (v4606 * 0x8a8519)
  t104 = (v4658 << 0x1b)
  t105 = (v4606 * 0x7f6d3c7)
  t106 = (v4660 + v4667)
  t107 = (v4620 * 0x7f6d3c7)
  t108 = (v4683 << 0x1b)
  t109 = (v4685 + v4671)
  t110 = (v4671 & v4700)
  t111 = (v4700 & v4692)
  t112 = zext<?>(v4718)
  t113 = zext<?>(v4727)
  t114 = concat(0x0, ((v4757 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v4765)
  t116 = zext<?>(v4770)
  t117 = zext<?>(v4775)
  t118 = (v4679 >> 0x1b)
  t119 = zext<?>(v4791)
  t120 = (v4654 >> 0x1b)
  t121 = zext<?>(v4807)
  t122 = (v4816 >> 0x1c)
  t123 = concat(0x0, (((~(v4834) & ~(v4838)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v4850)
  t125 = zext<?>(v4861)
  t126 = (v4871 >> 0x38)
  t127 = (v4869 >> 0x37)
  t128 = concat(extract<63:8>(v4891), (extract<7:0>(v4891) & 0x9))
  t129 = concat(0x80741, ((v4911 == 1) ? 0x1 : 0x0))
  t130 = concat(extract<63:8>(v4766), ((v4924 == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, (((v4510 == 1) ? 0x1 : 0x0) & ((v4924 == 1) ? 0x1 : 0x0)))
  t132 = concat(0x0, ((((v4510 == 1) ? 0x1 : 0x0) & ((v4924 == 1) ? 0x1 : 0x0)) | ((v4911 == 1) ? 0x1 : 0x0)))
  t133 = zext<?>(v4942)
  t134 = concat(0x80741, ((v4948 == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, ((((~(v4527) & ~(v4531)) == 1) ? 0x1 : 0x0) & ((v4948 == 1) ? 0x1 : 0x0)))
  t136 = concat(0x80741, (((~(v4961) & ~(v4965)) == 1) ? 0x1 : 0x0))
  t137 = concat(0x80741, ((((~(v4961) & ~(v4965)) == 1) ? 0x1 : 0x0) | ((((~(v4527) & ~(v4531)) == 1) ? 0x1 : 0x0) & ((v4948 == 1) ? 0x1 : 0x0))))
  t138 = concat(0x80741, (((((~(v4961) & ~(v4965)) == 1) ? 0x1 : 0x0) | ((((~(v4527) & ~(v4531)) == 1) ? 0x1 : 0x0) & ((v4948 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v4891) & 0x9)))
  t139 = concat(0x9a3ee9, (0x1e + extract<7:0>(v4873)))
  t140 = concat(0x9a3ee9, ((0x1e + extract<7:0>(v4873)) + ((((v4510 == 1) ? 0x1 : 0x0) & ((v4924 == 1) ? 0x1 : 0x0)) | ((v4911 == 1) ? 0x1 : 0x0))))
  t141 = concat(0x9a3ee9, (((0x1e + extract<7:0>(v4873)) + ((((v4510 == 1) ? 0x1 : 0x0) & ((v4924 == 1) ? 0x1 : 0x0)) | ((v4911 == 1) ? 0x1 : 0x0))) - (((((~(v4961) & ~(v4965)) == 1) ? 0x1 : 0x0) | ((((~(v4527) & ~(v4531)) == 1) ? 0x1 : 0x0) & ((v4948 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v4891) & 0x9))))
  t142 = concat(0x9a3ee9, ((((0x1e + extract<7:0>(v4873)) + ((((v4510 == 1) ? 0x1 : 0x0) & ((v4924 == 1) ? 0x1 : 0x0)) | ((v4911 == 1) ? 0x1 : 0x0))) - (((((~(v4961) & ~(v4965)) == 1) ? 0x1 : 0x0) | ((((~(v4527) & ~(v4531)) == 1) ? 0x1 : 0x0) & ((v4948 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v4891) & 0x9))) + 0xe6))
  t143 = zext<?>(v5017)
  t144 = zext<?>(v5020)
  t145 = zext<?>(v5023)
  t146 = zext<?>(v5031)
  t147 = zext<?>(v5036)
  t148 = zext<?>(v5047)
  t149 = zext<?>(v5055)
  t150 = zext<?>(v5064)
  t151 = zext<?>(v5075)
  t152 = zext<?>(v5080)
  t153 = (v5076 << 0x1c)
  t154 = (v5095 | v5088)
  t155 = zext<?>(v5104)
  t156 = concat(0x61bd0, ((v5114 == 1) ? 0x1 : 0x0))
  t157 = concat(extract<63:8>(v5065), ((v5127 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, (((v4757 == 1) ? 0x1 : 0x0) & ((v5127 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x0, ((((v4757 == 1) ? 0x1 : 0x0) & ((v5127 == 1) ? 0x1 : 0x0)) | ((v5114 == 1) ? 0x1 : 0x0)))
  t160 = concat(0x0, (((((v4757 == 1) ? 0x1 : 0x0) & ((v5127 == 1) ? 0x1 : 0x0)) | ((v5114 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5104)))
  t161 = (v5153 & v5155)
  t162 = concat(0x0, ((((((v4757 == 1) ? 0x1 : 0x0) & ((v5127 == 1) ? 0x1 : 0x0)) | ((v5114 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5104)) + 0x73))
  t163 = zext<?>(v5173)
  t164 = (v5174 << 0x38)
  t165 = (v5157 | v5176)
  t166 = (v5203 - v5183)
  t167 = (v5232 + v5211)
  t168 = (v5302 - v5271)
  t169 = (v5304 + v5295)
  t170 = (v5334 + v5326)
  t171 = (v5402 + v4057)
  t172 = (v5404 - v5366)
  t173 = (v5436 + v5434)
  t174 = (v5959 ^ v5955)
  t175 = (v5961 * v5955)
  t176 = (v5972 >> 0x3c)
  t177 = (v5981 >> 0x20)
  t178 = (v5983 >> (zext<64>(extract<7:0>(v5974)) & 0x3f))
  t179 = (v5990 ^ v5968)
  t180 = (v6005 * v5955)
  t181 = (v6018 ^ v6016)
  t182 = (v6020 * v6016)
  t183 = (v6031 >> 0x3c)
  t184 = (v6040 >> 0x20)
  t185 = (v6042 >> (zext<64>(extract<7:0>(v6033)) & 0x3f))
  t186 = (v6049 ^ v6027)
  t187 = (v6056 * v6016)
  t188 = (v6012 ^ v6063)
  t189 = (v6074 ^ v6067)
  t190 = (v6085 ^ v6083)
  t191 = (v6087 * v6083)
  t192 = (v6098 >> 0x3c)
  t193 = (v6107 >> 0x20)
  t194 = (v6109 >> (zext<64>(extract<7:0>(v6100)) & 0x3f))
  t195 = (v6116 ^ v6094)
  t196 = (v6123 * v6083)
  t197 = (v6130 ^ v6063)
  t198 = (v6143 ^ v6141)
  t199 = (v6147 * v6141)
  t200 = (v6158 >> 0x3c)
  t201 = (v6167 >> 0x20)
  t202 = (v6169 >> (zext<64>(extract<7:0>(v6160)) & 0x3f))
  t203 = (v6183 ^ v6134)
  t204 = (v6185 | v6076)
  t205 = (v6176 ^ v6154)
  t206 = (v6199 * v6141)
  t207 = (v6206 ^ v6063)
  t208 = (v6217 ^ v6210)
  t209 = (v6219 | v6192)
  t210 = concat(0x0, ((v6276 == 1) ? 0x1 : 0x0))
  t211 = (v6282 ^ v6280)
  t212 = (v6284 * v6280)
  t213 = (v6295 >> 0x3c)
  t214 = (v6304 >> 0x20)
  t215 = (v6306 >> (zext<64>(extract<7:0>(v6297)) & 0x3f))
  t216 = (v6313 ^ v6291)
  t217 = (v6324 * v6280)
  t218 = (v6331 ^ v6063)
  t219 = (v6380 + v6372)
  t220 = (v7114 ^ v7110)
  t221 = (v7116 * v7110)
  t222 = (v7127 >> 0x3c)
  t223 = (v7136 >> 0x20)
  t224 = (v7138 >> (zext<64>(extract<7:0>(v7129)) & 0x3f))
  t225 = (v7145 ^ v7123)
  t226 = (v7161 ^ v7159)
  t227 = (v7163 * v7159)
  t228 = (v7174 >> 0x3c)
  t229 = (v7183 >> 0x20)
  t230 = (v7185 >> (zext<64>(extract<7:0>(v7176)) & 0x3f))
  t231 = (v7152 * v7110)
  t232 = (v7192 ^ v7170)
  t233 = (v7203 * v7159)
  t234 = (v7210 ^ v7199)
  t235 = (v7223 ^ v7221)
  t236 = (v7225 * v7221)
  t237 = (v7236 >> 0x3c)
  t238 = (v7245 >> 0x20)
  t239 = (v7247 >> (zext<64>(extract<7:0>(v7238)) & 0x3f))
  t240 = (v7261 ^ v7214)
  t241 = (v7254 ^ v7232)
  t242 = (v7270 * v7221)
  t243 = (v7277 ^ v7199)
  t244 = (v7288 ^ v7281)
  t245 = (v7290 | v7263)
  t246 = (v7306 ^ v7304)
  t247 = (v7308 * v7304)
  t248 = (v7319 >> 0x3c)
  t249 = (v7328 >> 0x20)
  t250 = (v7330 >> (zext<64>(extract<7:0>(v7321)) & 0x3f))
  t251 = (v7337 ^ v7315)
  t252 = (v7344 * v7304)
  t253 = (v7351 ^ v7199)
  t254 = (v7362 ^ v7355)
  t255 = (v7364 | v7297)
  t256 = concat(0x0, ((v7406 == 1) ? 0x1 : 0x0))
  t257 = (v7434 ^ v7432)
  t258 = (v7436 * v7432)
  t259 = (v7447 >> 0x3c)
  t260 = (v7456 >> 0x20)
  t261 = (v7458 >> (zext<64>(extract<7:0>(v7449)) & 0x3f))
  t262 = (v7465 ^ v7443)
  t263 = (v7472 * v7432)
  t264 = (v7479 ^ v7199)
  t265 = (v7532 + v7524)
  t266 = (v7618 - v7609)
  t267 = (v7628 + v7620)
  t268 = -(v8114)
  t269 = -(v8130)
  t270 = (v8181 * v3224)
  t271 = (v8183 - v8130)
  t272 = (v8211 + v8203)
  t273 = (v8353 - v8355)
  t274 = (v8357 + v4077)
  t275 = -(v8446)
  t276 = (v8059 - v8446)
  t277 = (v8476 + v8468)
  t278 = (v8546 * v8548)
  t279 = (v8560 * v8554)
  t280 = (v8562 + v8550)
  t281 = (v8548 * v8558)
  t282 = (v8578 + v8574)
  t283 = (v8554 * v8544)
  t284 = (v8592 + v8580)
  t285 = (v8594 + v8588)
  t286 = extract<63:56>(v2048)
  t287 = extract<55:48>(v2048)
  t288 = extract<47:40>(v2048)
  t289 = extract<39:32>(v2048)
  t290 = extract<31:24>(v2048)
  t291 = extract<23:16>(v2048)
  t292 = extract<15:8>(v2048)
  t293 = extract<63:56>(v2050)
  t294 = extract<55:48>(v2050)
  t295 = extract<47:40>(v2050)
  t296 = extract<39:32>(v2050)
  t297 = extract<31:24>(v2050)
  t298 = extract<23:16>(v2050)
  t299 = extract<15:8>(v2050)
  t300 = extract<63:56>(v2054)
  t301 = extract<55:48>(v2054)
  t302 = extract<47:40>(v2054)
  t303 = extract<39:32>(v2054)
  t304 = extract<31:24>(v2054)
  t305 = extract<23:16>(v2054)
  t306 = extract<15:8>(v2054)
  t307 = extract<63:56>(v2058)
  t308 = extract<55:48>(v2058)
  t309 = extract<47:40>(v2058)
  t310 = extract<39:32>(v2058)
  t311 = extract<31:24>(v2058)
  t312 = extract<23:16>(v2058)
  t313 = extract<15:8>(v2058)
  t314 = extract<63:56>(v2056)
  t315 = extract<55:48>(v2056)
  t316 = extract<47:40>(v2056)
  t317 = extract<39:32>(v2056)
  t318 = extract<31:24>(v2056)
  t319 = extract<23:16>(v2056)
  t320 = extract<15:8>(v2056)
  t321 = extract<63:56>(v2051)
  t322 = extract<55:48>(v2051)
  t323 = extract<47:40>(v2051)
  t324 = extract<39:32>(v2051)
  t325 = extract<31:24>(v2051)
  t326 = extract<23:16>(v2051)
  t327 = extract<15:8>(v2051)
  t328 = extract<63:56>(v2053)
  t329 = extract<55:48>(v2053)
  t330 = extract<47:40>(v2053)
  t331 = extract<39:32>(v2053)
  t332 = extract<31:24>(v2053)
  t333 = extract<23:16>(v2053)
  t334 = extract<15:8>(v2053)
  t335 = extract<63:56>(v2055)
  t336 = extract<55:48>(v2055)
  t337 = extract<47:40>(v2055)
  t338 = extract<39:32>(v2055)
  t339 = extract<31:24>(v2055)
  t340 = extract<23:16>(v2055)
  t341 = extract<15:8>(v2055)
  t342 = extract<63:56>(v2057)
  t343 = extract<55:48>(v2057)
  t344 = extract<47:40>(v2057)
  t345 = extract<39:32>(v2057)
  t346 = extract<31:24>(v2057)
  t347 = extract<23:16>(v2057)
  t348 = extract<15:8>(v2057)
  t349 = extract<63:56>(v2403)
  t350 = extract<55:48>(v2403)
  t351 = extract<47:40>(v2403)
  t352 = extract<39:32>(v2403)
  t353 = extract<31:24>(v2403)
  t354 = extract<23:16>(v2403)
  t355 = extract<15:8>(v2403)
  t356 = extract<63:56>(v2059)
  t357 = extract<55:48>(v2059)
  t358 = extract<47:40>(v2059)
  t359 = extract<39:32>(v2059)
  t360 = extract<31:24>(v2059)
  t361 = extract<23:16>(v2059)
  t362 = extract<15:8>(v2059)
  t363 = extract<63:56>(v2049)
  t364 = extract<55:48>(v2049)
  t365 = extract<47:40>(v2049)
  t366 = extract<39:32>(v2049)
  t367 = extract<31:24>(v2049)
  t368 = extract<23:16>(v2049)
  t369 = extract<15:8>(v2049)
  t370 = extract<31:0>((0x70 + v2854))
  t371 = extract<31:0>(v2854)
  t372 = (v2884 & 0xfffffff)
  t373 = (v2877 & 0xfffffff)
  t374 = extract<31:0>(v2903)
  t375 = (v2910 & 0xfffffff)
  t376 = (v2895 - v2887)
  t377 = (v2929 + zext<?>(v2923))
  t378 = (v2932 & 0xfffffff)
  t379 = (v2970 - v2913)
  t380 = extract<31:0>(v2978)
  t381 = (extract<7:0>(v2978) + zext<?>(v2987))
  t382 = zext<?>(v3004)
  t383 = extract<63:56>(v3172)
  t384 = extract<55:48>(v3172)
  t385 = extract<47:40>(v3172)
  t386 = extract<39:32>(v3172)
  t387 = extract<31:24>(v3172)
  t388 = extract<23:16>(v3172)
  t389 = extract<15:8>(v3172)
  t390 = extract<63:56>(v3185)
  t391 = extract<55:48>(v3185)
  t392 = extract<47:40>(v3185)
  t393 = extract<39:32>(v3185)
  t394 = extract<31:24>(v3185)
  t395 = extract<23:16>(v3185)
  t396 = extract<15:8>(v3185)
  t397 = extract<63:56>(v3211)
  t398 = extract<55:48>(v3211)
  t399 = extract<47:40>(v3211)
  t400 = extract<39:32>(v3211)
  t401 = extract<31:24>(v3211)
  t402 = extract<23:16>(v3211)
  t403 = extract<15:8>(v3211)
  t404 = extract<63:56>(v3224)
  t405 = extract<55:48>(v3224)
  t406 = extract<47:40>(v3224)
  t407 = extract<39:32>(v3224)
  t408 = extract<31:24>(v3224)
  t409 = extract<23:16>(v3224)
  t410 = extract<15:8>(v3224)
  t411 = extract<63:56>(v3237)
  t412 = extract<55:48>(v3237)
  t413 = extract<47:40>(v3237)
  t414 = extract<39:32>(v3237)
  t415 = extract<31:24>(v3237)
  t416 = extract<23:16>(v3237)
  t417 = extract<15:8>(v3237)
  t418 = extract<63:56>(v3250)
  t419 = extract<55:48>(v3250)
  t420 = extract<47:40>(v3250)
  t421 = extract<39:32>(v3250)
  t422 = extract<31:24>(v3250)
  t423 = extract<23:16>(v3250)
  t424 = extract<15:8>(v3250)
  t425 = extract<31:0>((v2854 + v3274))
  t426 = (v3276 & 0xfffffff)
  t427 = (v3281 - 0x80)
  t428 = extract<31:0>((v3304 + v2903))
  t429 = (v3306 & 0xfffffff)
  t430 = ((((v3298 == 1) ? 0x1 : 0x0) & ((v3330 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2978))
  t431 = zext<?>(v3349)
  t432 = extract<31:0>((v2854 + v3435))
  t433 = (v3437 & 0xfffffff)
  t434 = (v3442 - 0xe0)
  t435 = extract<31:0>((v3465 + v2903))
  t436 = (v3467 & 0xfffffff)
  t437 = ((((v3459 == 1) ? 0x1 : 0x0) & ((v3491 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2978))
  t438 = zext<?>(v3510)
  t439 = extract<31:0>((0x68 + v2854))
  t440 = (v3619 & 0xfffffff)
  t441 = (v3624 - 0x68)
  t442 = (extract<31:0>(v2903) + extract<31:0>(v3647))
  t443 = (v3649 & 0xfffffff)
  t444 = ((((v3641 == 1) ? 0x1 : 0x0) & ((v3679 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2978))
  t445 = zext<?>(v3698)
  t446 = extract<63:56>(v4236)
  t447 = extract<55:48>(v4236)
  t448 = extract<47:40>(v4236)
  t449 = extract<39:32>(v4236)
  t450 = extract<31:24>(v4236)
  t451 = extract<23:16>(v4236)
  t452 = extract<15:8>(v4236)
  t453 = extract<31:0>(v4396)
  t454 = (v4398 & 0x2ce03a9)
  t455 = (v4401 + v4401)
  t456 = extract<31:0>((v4394 + v4396))
  t457 = (v4418 & 0xfffffff)
  t458 = -(v4409)
  t459 = (v4431 + extract<31:0>(v4396))
  t460 = (v4440 + 0x2ce03a9)
  t461 = (v4449 & 0xfffffff)
  t462 = (extract<31:0>(v4486) & 0xe820a)
  t463 = (v4423 - 0x2ce03a9)
  t464 = (v4458 - v4423)
  t465 = (extract<31:0>(v4468) + extract<31:0>(v4516))
  t466 = extract<63:56>(v4536)
  t467 = extract<55:48>(v4536)
  t468 = extract<47:40>(v4536)
  t469 = extract<39:32>(v4536)
  t470 = extract<31:24>(v4535)
  t471 = extract<23:16>(v4535)
  t472 = extract<15:8>(v4535)
  t473 = (0x8074105 + v4535)
  t474 = (v4557 - v4493)
  t475 = (v4568 - extract<31:0>(v4533))
  t476 = (v4557 & 0xfffffff)
  t477 = extract<31:24>(v4629)
  t478 = extract<23:16>(v4629)
  t479 = extract<15:8>(v4629)
  t480 = (v4577 & 0xfffffff)
  t481 = (extract<31:0>(v4692) + 0xef6b087)
  t482 = (v4718 & 0xfffffff)
  t483 = extract<63:56>(v4728)
  t484 = extract<55:48>(v4728)
  t485 = extract<47:40>(v4728)
  t486 = extract<39:32>(v4728)
  t487 = extract<31:24>(v4727)
  t488 = extract<23:16>(v4727)
  t489 = extract<15:8>(v4727)
  t490 = (v4727 - 0xef6b087)
  t491 = (extract<31:0>(v4606) * 0x142)
  t492 = (extract<31:0>(v4620) * 0x8a8519)
  t493 = (v4770 + v4765)
  t494 = (extract<31:0>(v4784) + v4775)
  t495 = (extract<31:0>(v4800) + v4791)
  t496 = (v4667 - v4702)
  t497 = (v4709 - v4702)
  t498 = ((extract<31:0>(v4840) + v4807) + zext<?>(v4844))
  t499 = (v4644 >> 0x1a)
  t500 = (v4629 - 0x8074105)
  t501 = (v4535 & 0xfffffff)
  t502 = (v4493 | extract<31:0>(v4533))
  t503 = (v4644 - v4629)
  t504 = ((((0x1e + extract<7:0>(v4873)) + ((((v4510 == 1) ? 0x1 : 0x0) & ((v4924 == 1) ? 0x1 : 0x0)) | ((v4911 == 1) ? 0x1 : 0x0))) - (((((~(v4961) & ~(v4965)) == 1) ? 0x1 : 0x0) | ((((~(v4527) & ~(v4531)) == 1) ? 0x1 : 0x0) & ((v4948 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v4891) & 0x9))) + 0xe6)
  t505 = zext<?>(v5016)
  t506 = extract<31:0>((v4862 + (v5018 * 0x4)))
  t507 = (v5020 & 0x3ff)
  t508 = (v5023 * 0x7f6d3c7)
  t509 = (v5031 + v4850)
  t510 = (v5036 << 0x1a)
  t511 = (extract<31:0>(v4818) + extract<31:0>(v4763))
  t512 = (v5055 + v5047)
  t513 = extract<31:0>((v5065 + v5073))
  t514 = (0xfffffff & v5075)
  t515 = (v5036 >> 0x2)
  t516 = (v5080 - 0x61bd0b3)
  t517 = (v5064 & 0xfffffff)
  t518 = ((((((v4757 == 1) ? 0x1 : 0x0) & ((v5127 == 1) ? 0x1 : 0x0)) | ((v5114 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5104)) + 0x73)
  t519 = zext<?>(v5172)
  t520 = extract<63:56>(v5183)
  t521 = extract<55:48>(v5183)
  t522 = extract<47:40>(v5183)
  t523 = extract<39:32>(v5183)
  t524 = extract<31:24>(v5183)
  t525 = extract<23:16>(v5183)
  t526 = extract<15:8>(v5183)
  t527 = extract<63:56>(v5248)
  t528 = extract<55:48>(v5248)
  t529 = extract<47:40>(v5248)
  t530 = extract<39:32>(v5248)
  t531 = extract<31:24>(v5248)
  t532 = extract<23:16>(v5248)
  t533 = extract<15:8>(v5248)
  t534 = extract<63:56>(v8130)
  t535 = extract<55:48>(v8130)
  t536 = extract<47:40>(v8130)
  t537 = extract<39:32>(v8130)
  t538 = extract<31:24>(v8130)
  t539 = extract<23:16>(v8130)
  t540 = extract<15:8>(v8130)
  t541 = extract<63:56>(v8336)
  t542 = extract<55:48>(v8336)
  t543 = extract<47:40>(v8336)
  t544 = extract<39:32>(v8336)
  t545 = extract<31:24>(v8336)
  t546 = extract<23:16>(v8336)
  t547 = extract<15:8>(v8336)
  t548 = extract<63:56>(v8425)
  t549 = extract<55:48>(v8425)
  t550 = extract<47:40>(v8425)
  t551 = extract<39:32>(v8425)
  t552 = extract<31:24>(v8425)
  t553 = extract<23:16>(v8425)
  t554 = extract<15:8>(v8425)
  t555 = extract<63:56>(v8525)
  t556 = extract<55:48>(v8525)
  t557 = extract<47:40>(v8525)
  t558 = extract<39:32>(v8525)
  t559 = extract<31:24>(v8525)
  t560 = extract<23:16>(v8525)
  t561 = extract<15:8>(v8525)
  t562 = extract<63:56>(v8614)
  t563 = extract<55:48>(v8614)
  t564 = extract<47:40>(v8614)
  t565 = extract<39:32>(v8614)
  t566 = extract<31:24>(v8614)
  t567 = extract<23:16>(v8614)
  t568 = extract<15:8>(v8614)
  t569 = extract<63:56>(v8832)
  t570 = extract<55:48>(v8832)
  t571 = extract<47:40>(v8832)
  t572 = extract<39:32>(v8832)
  t573 = extract<31:24>(v8832)
  t574 = extract<23:16>(v8832)
  t575 = extract<15:8>(v8832)
  t576 = extract<63:56>(v8808)
  t577 = extract<55:48>(v8808)
  t578 = extract<47:40>(v8808)
  t579 = extract<39:32>(v8808)
  t580 = extract<31:24>(v8808)
  t581 = extract<23:16>(v8808)
  t582 = extract<15:8>(v8808)
  t583 = extract<63:56>(v8830)
  t584 = extract<55:48>(v8830)
  t585 = extract<47:40>(v8830)
  t586 = extract<39:32>(v8830)
  t587 = extract<31:24>(v8830)
  t588 = extract<23:16>(v8830)
  t589 = extract<15:8>(v8830)
  t590 = extract<63:56>(v8816)
  t591 = extract<55:48>(v8816)
  t592 = extract<47:40>(v8816)
  t593 = extract<39:32>(v8816)
  t594 = extract<31:24>(v8816)
  t595 = extract<23:16>(v8816)
  t596 = extract<15:8>(v8816)
  t597 = extract<63:56>(v8848)
  t598 = extract<55:48>(v8848)
  t599 = extract<47:40>(v8848)
  t600 = extract<39:32>(v8848)
  t601 = extract<31:24>(v8848)
  t602 = extract<23:16>(v8848)
  t603 = extract<15:8>(v8848)
  t604 = extract<63:56>(v8838)
  t605 = extract<55:48>(v8838)
  t606 = extract<47:40>(v8838)
  t607 = extract<39:32>(v8838)
  t608 = extract<31:24>(v8838)
  t609 = extract<23:16>(v8838)
  t610 = extract<15:8>(v8838)
  t611 = extract<63:56>(v8846)
  t612 = extract<55:48>(v8846)
  t613 = extract<47:40>(v8846)
  t614 = extract<39:32>(v8846)
  t615 = extract<31:24>(v8846)
  t616 = extract<23:16>(v8846)
  t617 = extract<15:8>(v8846)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415dc931: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421e060f: mov rbp, rsp
    rbp = v2770;

    // 0x1421e0619: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1421e0650: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1421e0671: lea eax, [r8 + 0x70]
    rax = t1;

    // 0x1421e0675: mov rdi, r8
    rdi = v2854;

    // 0x1421e0678: mov r14, r8
    r14 = v2854;

    // 0x1421e067b: mov ecx, r8d
    rcx = t2;

    // 0x1421e067e: and ecx, ebx
    rcx = t3;

    // 0x1421e0680: and eax, ebx
    rax = t4;

    // 0x1421e0682: shr rdi, 0x1c
    rdi = t5;

    // 0x1421e0686: mov edx, edi
    rdx = t6;

    // 0x1421e0688: and edx, ebx
    rdx = t7;

    // 0x1421e068c: mov ecx, edi
    rcx = t8;

    // 0x1421e068e: adc ecx, 0
    rcx = t9;

    // 0x1421e0691: mov esi, ecx
    rsi = t9;

    // 0x1421e0693: shl rcx, 0x1c
    rcx = t10;

    // 0x1421e0697: or rax, rcx
    rax = t11;

    // 0x1421e069a: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1421e06a9: and esi, ebx
    rsi = t12;

    // 0x1421e06ab: shr r14, 0x38
    r14 = t13;

    // 0x1421e06b1: mov ecx, r14d
    rcx = t14;

    // 0x1421e06b4: adc cl, 0
    rcx = t15;

    // 0x1421e06b7: movzx ecx, cl
    rcx = t16;

    // 0x1421e06ba: shl rcx, 0x38
    rcx = t17;

    // 0x1421e06c8: and rax, rbx
    rax = t18;

    // 0x1421e06cb: or rax, rcx
    rax = t19;

    // 0x1421e06df: mov rdx, r10
    rdx = v3051;

    // 0x1421e06e2: sub rdx, rax
    rdx = t20;

    // 0x1421e06f0: sub rcx, rax
    rcx = t21;

    // 0x1421e06f3: lea r9, [rdx + rax]
    r9 = v3024;

    // 0x1421e06f7: sub rcx, rdx
    rcx = v3069;

    // 0x1421e0707: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1421e0740: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1421e074b: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1421e0757: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1421e076c: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1421e0775: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1421e0781: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1421e0790: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1421e07a8: lea ecx, [r8 + rdx]
    rcx = t22;

    // 0x1421e07b1: and ecx, esi
    rcx = t23;

    // 0x1421e07b8: setb r9b
    r9 = t24;

    // 0x1421e07bc: lea edx, [r9 + rdi]
    rdx = t25;

    // 0x1421e07c0: mov r11, rdx
    r11 = v3307;

    // 0x1421e07c3: shl r11, 0x1c
    r11 = t26;

    // 0x1421e07c7: or rcx, r11
    rcx = t27;

    // 0x1421e07d0: sete dl
    rdx = t28;

    // 0x1421e07d3: and r9b, dl
    r9 = t29;

    // 0x1421e07d6: add r9b, r14b
    r9 = t30;

    // 0x1421e07d9: movzx edx, r9b
    rdx = t31;

    // 0x1421e07dd: shl rdx, 0x38
    rdx = t32;

    // 0x1421e07e1: mov r11, rbx
    r11 = v3015;

    // 0x1421e07e4: and rcx, rbx
    rcx = t33;

    // 0x1421e07e7: or rcx, rdx
    rcx = t34;

    // 0x1421e07ea: mov rdx, r10
    rdx = v3051;

    // 0x1421e07ed: sub rdx, rcx
    rdx = t35;

    // 0x1421e07f0: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3033;

    // 0x1421e07ff: mov r9, rsi
    r9 = v3392;

    // 0x1421e0802: sub r9, rcx
    r9 = t36;

    // 0x1421e0805: add rcx, rdx
    rcx = v3369;

    // 0x1421e0808: sub r9, rdx
    r9 = v3396;

    // 0x1421e0818: lea eax, [r8 + rcx]
    rax = t37;

    // 0x1421e0821: and eax, edx
    rax = t38;

    // 0x1421e0827: setb dl
    rdx = t39;

    // 0x1421e082a: lea ecx, [rdx + rdi]
    rcx = t40;

    // 0x1421e082d: mov r9, rcx
    r9 = v3468;

    // 0x1421e0830: shl r9, 0x1c
    r9 = t41;

    // 0x1421e0834: or rax, r9
    rax = t42;

    // 0x1421e083d: sete cl
    rcx = t43;

    // 0x1421e0840: and dl, cl
    rdx = t44;

    // 0x1421e0842: add dl, r14b
    rdx = t45;

    // 0x1421e0845: movzx ecx, dl
    rcx = t46;

    // 0x1421e0848: shl rcx, 0x38
    rcx = t47;

    // 0x1421e084c: and rax, r11
    rax = t48;

    // 0x1421e084f: or rax, rcx
    rax = t49;

    // 0x1421e0852: mov rcx, r10
    rcx = v3051;

    // 0x1421e0855: sub rcx, rax
    rcx = t50;

    // 0x1421e085c: mov rdx, rsi
    rdx = v3392;

    // 0x1421e085f: sub rdx, rax
    rdx = t51;

    // 0x1421e0862: add rax, rcx
    rax = v3528;

    // 0x1421e0865: sub rdx, rcx
    rdx = v3551;

    // 0x1421e087f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3096;

    // 0x1421e0891: lea eax, [r8 + 0x68]
    rax = t52;

    // 0x1421e089a: and eax, ecx
    rax = t53;

    // 0x1421e08a1: setb cl
    rcx = t54;

    // 0x1421e08a4: add edi, ecx
    rdi = t55;

    // 0x1421e08a6: mov rdx, rdi
    rdx = v3650;

    // 0x1421e08a9: shl rdx, 0x1c
    rdx = t56;

    // 0x1421e08ad: or rax, rdx
    rax = t57;

    // 0x1421e08b6: sete dl
    rdx = t58;

    // 0x1421e08b9: and cl, dl
    rcx = t59;

    // 0x1421e08bb: add cl, r14b
    rcx = t60;

    // 0x1421e08be: movzx ecx, cl
    rcx = t61;

    // 0x1421e08c1: shl rcx, 0x38
    rcx = t62;

    // 0x1421e08c5: and rax, r11
    rax = t63;

    // 0x1421e08c8: or rax, rcx
    rax = t64;

    // 0x1421e08cb: mov rcx, r10
    rcx = v3051;

    // 0x1421e08ce: sub rcx, rax
    rcx = t65;

    // 0x1421e08dc: mov rdx, r8
    rdx = v3737;

    // 0x1421e08df: sub rdx, rax
    rdx = t66;

    // 0x1421e08e2: add rax, rcx
    rax = v3716;

    // 0x1421e08e5: sub rdx, rcx
    rdx = v3741;

    // 0x1421e0905: mov r14, r13
    r14 = v2873;

    // 0x1421e0927: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3198;

    // 0x1421e0935: mov r13, r8
    r13 = v3737;

    // 0x1421e0945: sub rcx, rdx
    rcx = v3850;

    // 0x1421e0948: add rax, rdx
    rax = v3858;

    // 0x1421e094f: mov rsi, r14
    rsi = v3792;

    // 0x1421e0956: add rax, rcx
    rax = v3878;

    // 0x1421e0963: mov rax, qword ptr [rcx + rax]
    rax = t67;

    // 0x1421e0978: mov r9, qword ptr [rbp - 0x60]
    r9 = v3224;

    // 0x1421e097c: mov rax, r9
    rax = v3935;

    // 0x1421e097f: sub rax, r8
    rax = t68;

    // 0x1421e0982: add rcx, rax
    rcx = t69;

    // 0x1421e098f: add rdx, rcx
    rdx = t70;

    // 0x1421e0992: mov r11, qword ptr [rbp - 8]
    r11 = v2841;

    // 0x1421e09ce: mov rcx, r11
    rcx = v3965;

    // 0x1421e0a00: add rcx, rax
    rcx = t71;

    // 0x1421e0a1a: add rcx, rax
    rcx = t72;

    // 0x1421e0a27: add rax, rcx
    rax = t73;

    // 0x1421e0a62: mov r14, qword ptr [rbp - 0x58]
    r14 = v3096;

    // 0x1421e0a6d: mov rdx, r9
    rdx = v3935;

    // 0x1421e0a70: sub rdx, r14
    rdx = t74;

    // 0x1421e0a77: sub rdx, r8
    rdx = t75;

    // 0x1421e0a7a: sub rdx, r10
    rdx = v4255;

    // 0x1421e0a8a: add rdx, rcx
    rdx = t76;

    // 0x1421e0a8d: mov rcx, r13
    rcx = v3840;

    // 0x1421e0a9a: sub rax, r10
    rax = v4309;

    // 0x1421e0aa1: sub rdx, rax
    rdx = v4280;

    // 0x1421e0aae: add rcx, rdx
    rcx = t77;

    // 0x1421e0ab4: add r8, r10
    r8 = v4347;

    // 0x1421e0ab7: add r8, rax
    r8 = v4355;

    // 0x1421e0abe: add r8, rcx
    r8 = v4363;

    // 0x1421e0aca: mov r13, qword ptr [rbp - 0x38]
    r13 = v3913;

    // 0x1421e0ace: mov eax, r13d
    rax = t78;

    // 0x1421e0ad1: and eax, ecx
    rax = t79;

    // 0x1421e0ad3: add eax, eax
    rax = t80;

    // 0x1421e0ad5: lea edx, [rcx + r13]
    rdx = t81;

    // 0x1421e0ade: and edx, esi
    rdx = t82;

    // 0x1421e0ae0: neg eax
    rax = t83;

    // 0x1421e0ae2: add eax, r13d
    rax = t84;

    // 0x1421e0ae5: add eax, 0x2ce03a9
    rax = t85;

    // 0x1421e0aea: and eax, esi
    rax = t86;

    // 0x1421e0aec: mov rsi, r13
    rsi = v4396;

    // 0x1421e0aef: shr rsi, 0x1c
    rsi = t87;

    // 0x1421e0afa: shr r13, 0x1b
    r13 = t88;

    // 0x1421e0afe: and r13d, 0xe820a
    r13 = t89;

    // 0x1421e0b0a: setb r15b
    r15 = t90;

    // 0x1421e0b13: seta r12b
    r12 = t91;

    // 0x1421e0b17: add esi, r15d
    rsi = t92;

    // 0x1421e0b23: add ecx, esi
    rcx = t93;

    // 0x1421e0b25: mov edx, ecx
    rdx = t93;

    // 0x1421e0b27: sub ecx, r13d
    rcx = t94;

    // 0x1421e0b2a: sub ecx, r12d
    rcx = t95;

    // 0x1421e0b2d: mov ebx, ecx
    rbx = t95;

    // 0x1421e0b2f: shl rcx, 0x1c
    rcx = t96;

    // 0x1421e0b33: or rax, rcx
    rax = t97;

    // 0x1421e0b3b: mov r14, rax
    r14 = v4595;

    // 0x1421e0b3e: and r14, rcx
    r14 = t98;

    // 0x1421e0b41: shr rax, 0x1b
    rax = t99;

    // 0x1421e0b45: and rax, rcx
    rax = t100;

    // 0x1421e0b4d: and edx, ecx
    rdx = t101;

    // 0x1421e0b52: and ebx, ecx
    rbx = t102;

    // 0x1421e0b5a: imul rsi, r14, 0x8a8519
    rsi = t103;

    // 0x1421e0b61: mov r8, rsi
    r8 = v4654;

    // 0x1421e0b64: shl r8, 0x1b
    r8 = t104;

    // 0x1421e0b68: imul r9, r14, 0x7f6d3c7
    r9 = t105;

    // 0x1421e0b6f: add r8, r9
    r8 = t106;

    // 0x1421e0b72: imul rcx, rax, 0x7f6d3c7
    rcx = t107;

    // 0x1421e0b79: mov rdi, rcx
    rdi = v4679;

    // 0x1421e0b7c: shl rdi, 0x1b
    rdi = t108;

    // 0x1421e0b80: add rdi, r8
    rdi = t109;

    // 0x1421e0b8d: and r8, rdx
    r8 = t110;

    // 0x1421e0b90: and rdx, rdi
    rdx = t111;

    // 0x1421e0b99: add edi, r10d
    rdi = t112;

    // 0x1421e0b9c: and edi, r11d
    rdi = t113;

    // 0x1421e0b9f: mov r11, rdi
    r11 = v4728;

    // 0x1421e0bab: setb dil
    rdi = t114;

    // 0x1421e0baf: imul r10d, r14d, 0x142
    r10 = t115;

    // 0x1421e0bb6: imul eax, eax, 0x8a8519
    rax = t116;

    // 0x1421e0bbc: add eax, r10d
    rax = t117;

    // 0x1421e0bbf: shr rcx, 0x1b
    rcx = t118;

    // 0x1421e0bc3: add ecx, eax
    rcx = t119;

    // 0x1421e0bc5: shr rsi, 0x1b
    rsi = t120;

    // 0x1421e0bc9: add esi, ecx
    rsi = t121;

    // 0x1421e0bcb: mov rax, rdx
    rax = v4709;

    // 0x1421e0bce: shr rax, 0x1c
    rax = t122;

    // 0x1421e0bd8: seta r14b
    r14 = t123;

    // 0x1421e0bdf: adc r14d, esi
    r14 = t124;

    // 0x1421e0be2: mov r9d, ebx
    r9 = t102;

    // 0x1421e0be5: shr r9d, 0x1a
    r9 = t125;

    // 0x1421e0be9: mov r11, qword ptr [rbp - 0x38]
    r11 = v3913;

    // 0x1421e0bed: mov rsi, r11
    rsi = v4869;

    // 0x1421e0bf0: shr rsi, 0x38
    rsi = t126;

    // 0x1421e0bf4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2792;

    // 0x1421e0bfd: shr r11, 0x37
    r11 = t127;

    // 0x1421e0c01: and r11b, 9
    r11 = t128;

    // 0x1421e0c0b: mov ecx, dword ptr [rbp - 0x68]
    rcx = t101;

    // 0x1421e0c11: setb r8b
    r8 = t129;

    // 0x1421e0c1c: sete r10b
    r10 = t130;

    // 0x1421e0c20: and r15b, r10b
    r15 = t131;

    // 0x1421e0c23: or r15b, r8b
    r15 = t132;

    // 0x1421e0c26: or r13d, r12d
    r13 = t133;

    // 0x1421e0c29: sete r8b
    r8 = t134;

    // 0x1421e0c2d: and r12b, r8b
    r12 = t135;

    // 0x1421e0c32: seta r8b
    r8 = t136;

    // 0x1421e0c36: or r8b, r12b
    r8 = t137;

    // 0x1421e0c39: add r8b, r11b
    r8 = t138;

    // 0x1421e0c3c: add dl, sil
    rdx = t139;

    // 0x1421e0c3f: add dl, r15b
    rdx = t140;

    // 0x1421e0c42: sub dl, r8b
    rdx = t141;

    // 0x1421e0c45: add dl, 0xe6
    rdx = t142;

    // 0x1421e0c48: movzx edx, dl
    rdx = t143;

    // 0x1421e0c4b: lea ecx, [r9 + rdx*4]
    rcx = t144;

    // 0x1421e0c4f: and ecx, 0x3ff
    rcx = t145;

    // 0x1421e0c55: imul ecx, ecx, 0x7f6d3c7
    rcx = t146;

    // 0x1421e0c5b: add ecx, r14d
    rcx = t147;

    // 0x1421e0c5e: mov edx, ecx
    rdx = t147;

    // 0x1421e0c60: shl edx, 0x1a
    rdx = t148;

    // 0x1421e0c63: add eax, edi
    rax = t149;

    // 0x1421e0c65: add eax, edx
    rax = t150;

    // 0x1421e0c6c: lea esi, [rax + rdx]
    rsi = t151;

    // 0x1421e0c74: and ebx, esi
    rbx = t152;

    // 0x1421e0c76: shl rsi, 0x1c
    rsi = t153;

    // 0x1421e0c7a: mov r8, qword ptr [rbp - 0x10]
    r8 = v4728;

    // 0x1421e0c7e: or r8, rsi
    r8 = t154;

    // 0x1421e0c81: shr ecx, 2
    rcx = t155;

    // 0x1421e0c86: setb dl
    rdx = t156;

    // 0x1421e0c8e: sete al
    rax = t157;

    // 0x1421e0c91: and dil, al
    rdi = t158;

    // 0x1421e0c94: or dil, dl
    rdi = t159;

    // 0x1421e0c97: add dil, cl
    rdi = t160;

    // 0x1421e0c9a: mov rcx, r8
    rcx = v5097;

    // 0x1421e0ca7: and rcx, rax
    rcx = t161;

    // 0x1421e0caa: add dil, 0x73
    rdi = t162;

    // 0x1421e0cae: movzx eax, dil
    rax = t163;

    // 0x1421e0cb2: shl rax, 0x38
    rax = t164;

    // 0x1421e0cb6: or rcx, rax
    rcx = t165;

    // 0x1421e0cc3: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2792;

    // 0x1421e0cca: mov r10, qword ptr [rbp - 0x58]
    r10 = v3096;

    // 0x1421e0cd1: sub rax, rcx
    rax = t166;

    // 0x1421e0cd4: mov rdx, rcx
    rdx = v5183;

    // 0x1421e0ce5: add rcx, rax
    rcx = t167;

    // 0x1421e0ce8: mov r9, qword ptr [rbp - 8]
    r9 = v2841;

    // 0x1421e0cf0: add rcx, rdx
    rcx = v5219;

    // 0x1421e0cfd: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4375;

    // 0x1421e0d05: mov r8, qword ptr [rbp - 0x28]
    r8 = v3136;

    // 0x1421e0d2d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3224;

    // 0x1421e0d31: sub rdx, r8
    rdx = t168;

    // 0x1421e0d34: add rdx, rcx
    rdx = t169;

    // 0x1421e0d37: mov r12, qword ptr [rbp - 0x30]
    r12 = v3792;

    // 0x1421e0d3f: sub rdx, rax
    rdx = v5312;

    // 0x1421e0d4c: add rcx, rdx
    rcx = t170;

    // 0x1421e0d4f: add rax, r8
    rax = v5271;

    // 0x1421e0d56: add rax, rcx
    rax = v5344;

    // 0x1421e0d73: mov r8, rsi
    r8 = v5192;

    // 0x1421e0d86: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4236;

    // 0x1421e0d8a: add rdx, qword ptr [rbp - 0x20]
    rdx = t171;

    // 0x1421e0d8e: mov r11, qword ptr [rbp - 0x50]
    r11 = v3033;

    // 0x1421e0d96: sub rdx, rcx
    rdx = t172;

    // 0x1421e0d99: sub rdx, rsi
    rdx = v5418;

    // 0x1421e0d9c: mov rdi, rdx
    rdi = v5426;

    // 0x1421e0da9: add rdx, rdi
    rdx = t173;

    // 0x1421e0daf: add rcx, rsi
    rcx = v5446;

    // 0x1421e0dc3: add rsi, rdx
    rsi = v5464;

    // 0x1421e0de1: mov r15, r8
    r15 = v5382;

    // 0x1421e0de4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4290;

    // 0x1421e0df8: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2811;

    // 0x1421e0dff: or rcx, r9
    rcx = v5528;

    // 0x1421e0e02: imul rcx, rax
    rcx = v5520;

    // 0x1421e0e16: mov rax, qword ptr [rbp - 0x90]
    rax = v2957;

    // 0x1421e0e1d: mov rdi, rax
    rdi = v5559;

    // 0x1421e0e20: xor rdi, rsi
    rdi = v5557;

    // 0x1421e0e27: mov rcx, rdi
    rcx = v5570;

    // 0x1421e0e2e: mov rbx, rdi
    rbx = v5570;

    // 0x1421e0e42: mov r9, rax
    r9 = v5559;

    // 0x1421e0e45: mov r10, rax
    r10 = v5559;

    // 0x1421e0e48: xor r9, r8
    r9 = v5599;

    // 0x1421e0e4f: mov rcx, r9
    rcx = v5612;

    // 0x1421e0e56: mov rax, r9
    rax = v5612;

    // 0x1421e0e67: mov r14, rbx
    r14 = v5648;

    // 0x1421e0e7b: mov r8, r10
    r8 = v5603;

    // 0x1421e0e7e: xor r8, rdi
    r8 = v5665;

    // 0x1421e0e85: mov rcx, r8
    rcx = v5676;

    // 0x1421e0e8c: mov rsi, r8
    rsi = v5676;

    // 0x1421e0eaa: mov r8, r10
    r8 = v5603;

    // 0x1421e0ead: mov rbx, r10
    rbx = v5603;

    // 0x1421e0eb0: xor r8, rdi
    r8 = v5723;

    // 0x1421e0eb7: mov rcx, r8
    rcx = v5736;

    // 0x1421e0ebe: mov r9, r8
    r9 = v5736;

    // 0x1421e0f13: mov r9, r10
    r9 = v5603;

    // 0x1421e0f16: xor r9, r8
    r9 = v5845;

    // 0x1421e0f1d: mov rcx, r9
    rcx = v5856;

    // 0x1421e0f24: mov r10, r9
    r10 = v5856;

    // 0x1421e0f61: sub rax, rsi
    rax = v5939;

    // 0x1421e0f68: mov r14, rax
    r14 = v5949;

    // 0x1421e0f75: mov r8, qword ptr [rbp - 0x40]
    r8 = v3211;

    // 0x1421e0f79: mov r9, r8
    r9 = v5957;

    // 0x1421e0f7c: xor r9, rdi
    r9 = t174;

    // 0x1421e0f7f: imul r9, rdi
    r9 = t175;

    // 0x1421e0f83: mov rcx, r9
    rcx = v5968;

    // 0x1421e0f86: shr rcx, 0x3c
    rcx = t176;

    // 0x1421e0f8a: mov rax, r9
    rax = v5968;

    // 0x1421e0f8d: shr rax, 0x20
    rax = t177;

    // 0x1421e0f91: shr rax, cl
    rax = t178;

    // 0x1421e0f94: add r14, rsi
    r14 = v5935;

    // 0x1421e0f97: xor rax, r9
    rax = t179;

    // 0x1421e0f9a: imul rax, rdi
    rax = t180;

    // 0x1421e0fa8: mov r9, r8
    r9 = v5957;

    // 0x1421e0fab: xor r9, rdi
    r9 = t181;

    // 0x1421e0fae: imul r9, rdi
    r9 = t182;

    // 0x1421e0fb2: mov rcx, r9
    rcx = v6027;

    // 0x1421e0fb5: shr rcx, 0x3c
    rcx = t183;

    // 0x1421e0fb9: mov rsi, r9
    rsi = v6027;

    // 0x1421e0fbc: shr rsi, 0x20
    rsi = t184;

    // 0x1421e0fc0: shr rsi, cl
    rsi = t185;

    // 0x1421e0fc3: xor rsi, r9
    rsi = t186;

    // 0x1421e0fc6: imul rsi, rdi
    rsi = t187;

    // 0x1421e0fca: xor rax, rsi
    rax = t188;

    // 0x1421e0fd7: xor rdi, rax
    rdi = t189;

    // 0x1421e0fe4: mov r10, r8
    r10 = v5957;

    // 0x1421e0fe7: xor r10, r9
    r10 = t190;

    // 0x1421e0fea: imul r10, r9
    r10 = t191;

    // 0x1421e0fee: mov rcx, r10
    rcx = v6094;

    // 0x1421e0ff1: shr rcx, 0x3c
    rcx = t192;

    // 0x1421e0ff5: mov rax, r10
    rax = v6094;

    // 0x1421e0ff8: shr rax, 0x20
    rax = t193;

    // 0x1421e0ffc: shr rax, cl
    rax = t194;

    // 0x1421e0fff: xor rax, r10
    rax = t195;

    // 0x1421e1002: imul rax, r9
    rax = t196;

    // 0x1421e1006: xor rax, rsi
    rax = t197;

    // 0x1421e1013: mov r10, r8
    r10 = v5957;

    // 0x1421e1016: mov r13, r8
    r13 = v5957;

    // 0x1421e1019: xor r10, r9
    r10 = t198;

    // 0x1421e101c: imul r10, r9
    r10 = t199;

    // 0x1421e1020: mov rcx, r10
    rcx = v6154;

    // 0x1421e1023: shr rcx, 0x3c
    rcx = t200;

    // 0x1421e1027: mov r11, r10
    r11 = v6154;

    // 0x1421e102a: shr r11, 0x20
    r11 = t201;

    // 0x1421e102e: shr r11, cl
    r11 = t202;

    // 0x1421e103b: xor rcx, rax
    rcx = t203;

    // 0x1421e103e: or rcx, rdi
    rcx = t204;

    // 0x1421e1041: xor r11, r10
    r11 = t205;

    // 0x1421e1044: imul r11, r9
    r11 = t206;

    // 0x1421e1048: xor r11, rsi
    r11 = t207;

    // 0x1421e1055: xor rax, r11
    rax = t208;

    // 0x1421e105b: mov r8, r12
    r8 = v5320;

    // 0x1421e106f: sub r9, r14
    r9 = v6248;

    // 0x1421e1076: mov r15, r9
    r15 = v6258;

    // 0x1421e107c: or rax, rcx
    rax = t209;

    // 0x1421e107f: sete r11b
    r11 = t210;

    // 0x1421e108d: mov r9, r13
    r9 = v6145;

    // 0x1421e1090: xor r9, rdi
    r9 = t211;

    // 0x1421e1093: imul r9, rdi
    r9 = t212;

    // 0x1421e1097: mov rcx, r9
    rcx = v6291;

    // 0x1421e109a: shr rcx, 0x3c
    rcx = t213;

    // 0x1421e109e: mov r10, r9
    r10 = v6291;

    // 0x1421e10a1: shr r10, 0x20
    r10 = t214;

    // 0x1421e10a5: shr r10, cl
    r10 = t215;

    // 0x1421e10b5: xor r10, r9
    r10 = t216;

    // 0x1421e10b8: imul r10, rdi
    r10 = t217;

    // 0x1421e10bc: xor r10, rsi
    r10 = t218;

    // 0x1421e10c6: sub r10, r14
    r10 = v6335;

    // 0x1421e10cd: sub r10, r15
    r10 = v6353;

    // 0x1421e10da: add rsi, r10
    rsi = t219;

    // 0x1421e111b: mov r10, r9
    r10 = v6470;

    // 0x1421e1127: mov rsi, rbx
    rsi = v5727;

    // 0x1421e1146: mov rdi, r12
    rdi = v6416;

    // 0x1421e11c9: mov rsi, rdi
    rsi = v6718;

    // 0x1421e11d3: mov rcx, rsi
    rcx = v6737;

    // 0x1421e11da: mov r11, rsi
    r11 = v6737;

    // 0x1421e11ee: mov rbx, rdi
    rbx = v6718;

    // 0x1421e11f8: mov rcx, rbx
    rcx = v6777;

    // 0x1421e11ff: mov rdx, rbx
    rdx = v6777;

    // 0x1421e121a: mov rsi, rdx
    rsi = v6828;

    // 0x1421e121d: sub rsi, r9
    rsi = v6835;

    // 0x1421e122a: mov r9, rdi
    r9 = v6718;

    // 0x1421e1234: mov rcx, r9
    rcx = v6856;

    // 0x1421e123b: mov rax, r9
    rax = v6856;

    // 0x1421e1266: mov r8, rdi
    r8 = v6718;

    // 0x1421e1270: mov rcx, r8
    rcx = v6924;

    // 0x1421e1277: mov r9, r8
    r9 = v6924;

    // 0x1421e12bc: mov rcx, rdi
    rcx = v7007;

    // 0x1421e12c3: mov r8, rdi
    r8 = v7007;

    // 0x1421e12d7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3792;

    // 0x1421e12fc: mov rdi, rsi
    rdi = v7079;

    // 0x1421e12ff: sub r10, r13
    r10 = v6474;

    // 0x1421e130c: add r12, r10
    r12 = v7100;

    // 0x1421e1319: mov r11, qword ptr [rbp - 0x40]
    r11 = v3211;

    // 0x1421e131d: mov r8, r11
    r8 = v7112;

    // 0x1421e1320: xor r8, rax
    r8 = t220;

    // 0x1421e1323: imul r8, rax
    r8 = t221;

    // 0x1421e1327: mov rcx, r8
    rcx = v7123;

    // 0x1421e132a: shr rcx, 0x3c
    rcx = t222;

    // 0x1421e132e: mov rsi, r8
    rsi = v7123;

    // 0x1421e1331: shr rsi, 0x20
    rsi = t223;

    // 0x1421e1335: shr rsi, cl
    rsi = t224;

    // 0x1421e1338: xor rsi, r8
    rsi = t225;

    // 0x1421e1345: mov r9, r11
    r9 = v7112;

    // 0x1421e1348: xor r9, r8
    r9 = t226;

    // 0x1421e134b: imul r9, r8
    r9 = t227;

    // 0x1421e134f: mov rcx, r9
    rcx = v7170;

    // 0x1421e1352: shr rcx, 0x3c
    rcx = t228;

    // 0x1421e1356: mov r10, r9
    r10 = v7170;

    // 0x1421e1359: shr r10, 0x20
    r10 = t229;

    // 0x1421e135d: shr r10, cl
    r10 = t230;

    // 0x1421e1360: imul rsi, rax
    rsi = t231;

    // 0x1421e1364: xor r10, r9
    r10 = t232;

    // 0x1421e1367: imul r10, r8
    r10 = t233;

    // 0x1421e136b: xor r10, rsi
    r10 = t234;

    // 0x1421e1378: mov r8, r11
    r8 = v7112;

    // 0x1421e137b: xor r8, rax
    r8 = t235;

    // 0x1421e137e: imul r8, rax
    r8 = t236;

    // 0x1421e1382: mov rcx, r8
    rcx = v7232;

    // 0x1421e1385: shr rcx, 0x3c
    rcx = t237;

    // 0x1421e1389: mov r9, r8
    r9 = v7232;

    // 0x1421e138c: shr r9, 0x20
    r9 = t238;

    // 0x1421e1390: shr r9, cl
    r9 = t239;

    // 0x1421e139d: xor rcx, r10
    rcx = t240;

    // 0x1421e13a0: xor r9, r8
    r9 = t241;

    // 0x1421e13a3: imul r9, rax
    r9 = t242;

    // 0x1421e13a7: xor r9, rsi
    r9 = t243;

    // 0x1421e13b4: xor rax, r9
    rax = t244;

    // 0x1421e13b7: or rax, rcx
    rax = t245;

    // 0x1421e13c4: mov r9, r11
    r9 = v7112;

    // 0x1421e13c7: xor r9, r8
    r9 = t246;

    // 0x1421e13ca: imul r9, r8
    r9 = t247;

    // 0x1421e13ce: mov rcx, r9
    rcx = v7315;

    // 0x1421e13d1: shr rcx, 0x3c
    rcx = t248;

    // 0x1421e13d5: mov r10, r9
    r10 = v7315;

    // 0x1421e13d8: shr r10, 0x20
    r10 = t249;

    // 0x1421e13dc: shr r10, cl
    r10 = t250;

    // 0x1421e13df: xor r10, r9
    r10 = t251;

    // 0x1421e13e2: imul r10, r8
    r10 = t252;

    // 0x1421e13e6: xor r10, rsi
    r10 = t253;

    // 0x1421e13f3: xor rcx, r10
    rcx = t254;

    // 0x1421e13f6: mov r8, qword ptr [rbp - 8]
    r8 = v2841;

    // 0x1421e13fd: mov r10, qword ptr [rbp - 0x48]
    r10 = v2792;

    // 0x1421e1410: or rcx, rax
    rcx = t255;

    // 0x1421e1418: sete al
    rax = t256;

    // 0x1421e141e: mov rbx, rax
    rbx = v7412;

    // 0x1421e1432: mov r9, r11
    r9 = v7112;

    // 0x1421e1435: xor r9, rax
    r9 = t257;

    // 0x1421e1438: imul r9, rax
    r9 = t258;

    // 0x1421e143c: mov rcx, r9
    rcx = v7443;

    // 0x1421e143f: shr rcx, 0x3c
    rcx = t259;

    // 0x1421e1443: mov r8, r9
    r8 = v7443;

    // 0x1421e1446: shr r8, 0x20
    r8 = t260;

    // 0x1421e144a: shr r8, cl
    r8 = t261;

    // 0x1421e144d: xor r8, r9
    r8 = t262;

    // 0x1421e1450: imul r8, rax
    r8 = t263;

    // 0x1421e1454: xor r8, rsi
    r8 = t264;

    // 0x1421e1457: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5997;

    // 0x1421e145e: sub r8, rcx
    r8 = v7483;

    // 0x1421e1461: sub r8, qword ptr [rbp - 0x68]
    r8 = v7492;

    // 0x1421e1465: sub r8, qword ptr [rbp - 0x70]
    r8 = v7500;

    // 0x1421e1469: sub r8, r13
    r8 = v7508;

    // 0x1421e146c: sub r8, r12
    r8 = v7516;

    // 0x1421e1479: add rax, r8
    rax = t265;

    // 0x1421e147c: add rcx, qword ptr [rbp - 0xa0]
    rcx = v3159;

    // 0x1421e1483: add rcx, qword ptr [rbp - 0x80]
    rcx = v7542;

    // 0x1421e1487: add rcx, r13
    rcx = v7550;

    // 0x1421e148a: add rcx, r12
    rcx = v7558;

    // 0x1421e149e: add rsi, rax
    rsi = v7576;

    // 0x1421e14b2: mov r13, r10
    r13 = v7375;

    // 0x1421e14b5: mov rax, qword ptr [rbp - 0x88]
    rax = v3172;

    // 0x1421e14bc: sub rax, rcx
    rax = t266;

    // 0x1421e14c9: add r10, rax
    r10 = t267;

    // 0x1421e14d6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5917;

    // 0x1421e14fd: add rcx, rsi
    rcx = v7609;

    // 0x1421e1510: mov r11, qword ptr [rbp - 0x50]
    r11 = v3033;

    // 0x1421e1518: add rsi, rax
    rsi = v7693;

    // 0x1421e151b: sub r10, rsi
    r10 = v7630;

    // 0x1421e1528: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5801;

    // 0x1421e152f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6230;

    // 0x1421e1537: add r14, rsi
    r14 = v7715;

    // 0x1421e154a: mov r12, rdi
    r12 = v7090;

    // 0x1421e155f: add rdx, r15
    rdx = v7774;

    // 0x1421e156d: sub r15, rdx
    r15 = v7648;

    // 0x1421e157a: add rdx, r15
    rdx = v7807;

    // 0x1421e1585: mov rdi, rbx
    rdi = v7725;

    // 0x1421e1588: sub r15, rdx
    r15 = v7799;

    // 0x1421e1595: add rsi, r15
    rsi = v7842;

    // 0x1421e1598: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6424;

    // 0x1421e15a4: sub r15, rsi
    r15 = v7834;

    // 0x1421e15b1: add rsi, r15
    rsi = v7877;

    // 0x1421e15b4: mov r8, r12
    r8 = v7757;

    // 0x1421e15bf: or r8, rdx
    r8 = v7852;

    // 0x1421e15c2: mov rdx, r8
    rdx = v7904;

    // 0x1421e15c5: or rdx, rbx
    rdx = v7725;

    // 0x1421e15cc: add rax, rcx
    rax = v7665;

    // 0x1421e15df: add rax, rdx
    rax = v7924;

    // 0x1421e15e2: sub rcx, rdx
    rcx = v7941;

    // 0x1421e15f2: mov r12, qword ptr [rbp - 0x78]
    r12 = v7384;

    // 0x1421e15fa: sub rcx, rdx
    rcx = v7957;

    // 0x1421e160a: add rdx, rax
    rdx = v7949;

    // 0x1421e161a: mov r10, qword ptr [rbp - 0xc8]
    r10 = v7412;

    // 0x1421e1625: add rax, rsi
    rax = v8009;

    // 0x1421e1628: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2673;

    // 0x1421e162f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7588;

    // 0x1421e1663: or rsi, qword ptr [rbp - 0xa8]
    rsi = v2811;

    // 0x1421e1674: mov rax, qword ptr [rbp - 0x90]
    rax = v2957;

    // 0x1421e167f: mov r13, qword ptr [rbp - 0x10]
    r13 = v5183;

    // 0x1421e1683: sub rax, r13
    rax = t268;

    // 0x1421e1686: mov rdx, rax
    rdx = v8116;

    // 0x1421e168d: add r13, rdx
    r13 = v8114;

    // 0x1421e1690: sub rcx, r13
    rcx = t269;

    // 0x1421e169b: add rdx, rcx
    rdx = v8157;

    // 0x1421e169e: sub rax, rdx
    rax = v8116;

    // 0x1421e16af: imul r11, qword ptr [rbp - 0x60]
    r11 = t270;

    // 0x1421e16b4: sub r11, r13
    r11 = t271;

    // 0x1421e16b7: sub r11, rcx
    r11 = v8187;

    // 0x1421e16ba: sub r11, rax
    r11 = v8195;

    // 0x1421e16c7: add rdi, r11
    rdi = t272;

    // 0x1421e16ca: mov rdx, qword ptr [rbp - 8]
    rdx = v7759;

    // 0x1421e16ce: add rdx, r14
    rdx = v7731;

    // 0x1421e16d5: or rsi, r8
    rsi = v8099;

    // 0x1421e16f1: sub r15, qword ptr [rbp - 0x40]
    r15 = v7869;

    // 0x1421e16ff: add r13, r15
    r13 = v8286;

    // 0x1421e1706: mov r14, r12
    r14 = v7975;

    // 0x1421e1709: or r14, r10
    r14 = v8017;

    // 0x1421e170c: mov r12, r10
    r12 = v8017;

    // 0x1421e170f: mov r10, rsi
    r10 = v8242;

    // 0x1421e1712: or r10, r14
    r10 = v8311;

    // 0x1421e171f: imul rdx, r10
    rdx = v8320;

    // 0x1421e1730: imul r10, qword ptr [rbp - 0xe0]
    r10 = v3185;

    // 0x1421e1738: mov r11, qword ptr [rbp - 0x98]
    r11 = v2673;

    // 0x1421e1743: mov r10, qword ptr [rbp - 0x60]
    r10 = v3224;

    // 0x1421e1747: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8130;

    // 0x1421e174b: sub r10, rdx
    r10 = t273;

    // 0x1421e174e: add r10, qword ptr [rbp - 0xd8]
    r10 = t274;

    // 0x1421e1755: add rdx, rcx
    rdx = v8355;

    // 0x1421e1758: sub r10, rcx
    r10 = v8365;

    // 0x1421e175b: add rdx, rax
    rdx = v8373;

    // 0x1421e175e: sub r10, rax
    r10 = v8381;

    // 0x1421e1761: add rdx, rdi
    rdx = v8389;

    // 0x1421e1764: sub r10, rdi
    r10 = v8397;

    // 0x1421e176b: add r10, rdx
    r10 = v8405;

    // 0x1421e177b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3237;

    // 0x1421e1782: sub rax, rdx
    rax = t275;

    // 0x1421e178a: sub rbx, rdx
    rbx = t276;

    // 0x1421e178d: sub rbx, rax
    rbx = v8460;

    // 0x1421e179a: add rcx, rbx
    rcx = t277;

    // 0x1421e17a2: add rcx, rax
    rcx = v8456;

    // 0x1421e17a5: add rdx, rcx
    rdx = v8446;

    // 0x1421e17ab: or r8, r14
    r8 = v8302;

    // 0x1421e17b2: add r8, rdx
    r8 = v8498;

    // 0x1421e17ca: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3250;

    // 0x1421e17d1: imul rcx, r8
    rcx = t278;

    // 0x1421e17d5: imul rsi, r8
    rsi = v8548;

    // 0x1421e17e7: imul rdi, rsi
    rdi = t279;

    // 0x1421e17eb: add rdi, rcx
    rdi = t280;

    // 0x1421e17ee: imul r8, rdx
    r8 = t281;

    // 0x1421e17f2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8068;

    // 0x1421e17f6: add rcx, r8
    rcx = t282;

    // 0x1421e17f9: imul rsi, rax
    rsi = t283;

    // 0x1421e1807: add rax, rcx
    rax = t284;

    // 0x1421e180a: add rax, rsi
    rax = t285;

    // 0x1421e1811: add rax, rdi
    rax = v8566;

    // 0x1421e181b: mov rdx, qword ptr [rbp - 8]
    rdx = v8223;

    // 0x1421e1833: add rax, qword ptr [rbp - 0x48]
    rax = v8645;

    // 0x1421e183e: sub r15, r13
    r15 = v8278;

    // 0x1421e184b: add rax, r15
    rax = v8680;

    // 0x1421e1852: add r9, qword ptr [rbp - 0x58]
    r9 = v3096;

    // 0x1421e1856: add r9, qword ptr [rbp - 0x88]
    r9 = v8694;

    // 0x1421e185d: add r9, qword ptr [rbp - 0x28]
    r9 = v8702;

    // 0x1421e1861: add r9, qword ptr [rbp - 0x20]
    r9 = v8710;

    // 0x1421e1865: add r9, qword ptr [rbp - 0x40]
    r9 = v8718;

    // 0x1421e1869: add r9, r13
    r9 = v8726;

    // 0x1421e186c: add r9, rax
    r9 = v8734;

    // 0x1421e1880: mov r12, r11
    r12 = v8340;

    // 0x1421e188a: pop rbp
    rbp = v2057;

    // 0x140491320: mov rsp, r12
    rsp = v8768;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8023;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8336;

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
    rax = v8425;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v8525;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8614;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140164062: mov rax, rcx
    rax = v8796;

    // 0x14016406f: mov r8, rcx
    r8 = v8796;

    // 0x140164076: mov r14, r8
    r14 = v8984;

    // 0x14016407d: mov rcx, r8
    rcx = v8984;

    // 0x14016408e: xor r14, rax
    r14 = 0x2d3425d558a3f9b2;

    // 0x140164098: xor r12d, 0x240414f
    r12 = 0x1;

    // 0x140164120: imul r13, r14
    r13 = 0x20c8436fbc449efc;

    // 0x140164159: mov r9, rcx
    r9 = v9149;

    // 0x14016416d: imul rbp, r14
    rbp = 0x29ea0e7fd035e99e;

    // 0x14016417b: mov r8, rdi
    r8 = v9184;

    // 0x14014ff78: mov rsi, r8
    rsi = v9225;

    // 0x14014ff7b: mov rax, rcx
    rax = v9202;

    // 0x14014ff88: mov r10, rsi
    r10 = v9295;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9303;

    // 0x14014ff96: mov rcx, r10
    rcx = v9303;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9167;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v9195;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v9359;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef20;

    // 0x140097d91: mov r9, rdx
    r9 = v9422;

    // 0x140097d94: mov rax, rcx
    rax = v9399;

    // 0x140097da1: mov r10, rcx
    r10 = v9399;

    // 0x140097da8: mov rsi, r10
    rsi = v9480;

    // 0x140097daf: mov rcx, r10
    rcx = v9480;

    // 0x140097db6: shr rsi, cl
    rsi = v9486;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v9535;

    // 0x140097e1c: mov rax, r10
    rax = v9572;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t286;
    *(uint8_t*)0x7fff001fee4e = t287;
    *(uint8_t*)0x7fff001fee4d = t288;
    *(uint8_t*)0x7fff001fee4c = t289;
    *(uint8_t*)0x7fff001fee4b = t290;
    *(uint8_t*)0x7fff001fee4a = t291;
    *(uint8_t*)0x7fff001fee49 = t292;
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
    *(uint8_t*)0x7fff001fee77 = t293;
    *(uint8_t*)0x7fff001fee76 = t294;
    *(uint8_t*)0x7fff001fee75 = t295;
    *(uint8_t*)0x7fff001fee74 = t296;
    *(uint8_t*)0x7fff001fee73 = t297;
    *(uint8_t*)0x7fff001fee72 = t298;
    *(uint8_t*)0x7fff001fee71 = t299;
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
    *(uint8_t*)0x7fff001fee97 = t300;
    *(uint8_t*)0x7fff001fee96 = t301;
    *(uint8_t*)0x7fff001fee95 = t302;
    *(uint8_t*)0x7fff001fee94 = t303;
    *(uint8_t*)0x7fff001fee93 = t304;
    *(uint8_t*)0x7fff001fee92 = t305;
    *(uint8_t*)0x7fff001fee91 = t306;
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
    *(uint8_t*)0x7fff001feecf = t307;
    *(uint8_t*)0x7fff001feece = t308;
    *(uint8_t*)0x7fff001feecd = t309;
    *(uint8_t*)0x7fff001feecc = t310;
    *(uint8_t*)0x7fff001feecb = t311;
    *(uint8_t*)0x7fff001feeca = t312;
    *(uint8_t*)0x7fff001feec9 = t313;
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
    *(uint8_t*)0x7fff001fee27 = t314;
    *(uint8_t*)0x7fff001fee26 = t315;
    *(uint8_t*)0x7fff001fee25 = t316;
    *(uint8_t*)0x7fff001fee24 = t317;
    *(uint8_t*)0x7fff001fee23 = t318;
    *(uint8_t*)0x7fff001fee22 = t319;
    *(uint8_t*)0x7fff001fee21 = t320;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t321;
    *(uint8_t*)0x7fff001fef2e = t322;
    *(uint8_t*)0x7fff001fef2d = t323;
    *(uint8_t*)0x7fff001fef2c = t324;
    *(uint8_t*)0x7fff001fef2b = t325;
    *(uint8_t*)0x7fff001fef2a = t326;
    *(uint8_t*)0x7fff001fef29 = t327;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t328;
    *(uint8_t*)0x7fff001fef3e = t329;
    *(uint8_t*)0x7fff001fef3d = t330;
    *(uint8_t*)0x7fff001fef3c = t331;
    *(uint8_t*)0x7fff001fef3b = t332;
    *(uint8_t*)0x7fff001fef3a = t333;
    *(uint8_t*)0x7fff001fef39 = t334;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t335;
    *(uint8_t*)0x7fff001fef46 = t336;
    *(uint8_t*)0x7fff001fef45 = t337;
    *(uint8_t*)0x7fff001fef44 = t338;
    *(uint8_t*)0x7fff001fef43 = t339;
    *(uint8_t*)0x7fff001fef42 = t340;
    *(uint8_t*)0x7fff001fef41 = t341;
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
    *(uint8_t*)0x7fff001fef67 = t342;
    *(uint8_t*)0x7fff001fef66 = t343;
    *(uint8_t*)0x7fff001fef65 = t344;
    *(uint8_t*)0x7fff001fef64 = t345;
    *(uint8_t*)0x7fff001fef63 = t346;
    *(uint8_t*)0x7fff001fef62 = t347;
    *(uint8_t*)0x7fff001fef61 = t348;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t349;
    *(uint8_t*)0x7fff001fef96 = t350;
    *(uint8_t*)0x7fff001fef95 = t351;
    *(uint8_t*)0x7fff001fef94 = t352;
    *(uint8_t*)0x7fff001fef93 = t353;
    *(uint8_t*)0x7fff001fef92 = t354;
    *(uint8_t*)0x7fff001fef91 = t355;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t356;
    *(uint8_t*)0x7fff001fef9e = t357;
    *(uint8_t*)0x7fff001fef9d = t358;
    *(uint8_t*)0x7fff001fef9c = t359;
    *(uint8_t*)0x7fff001fef9b = t360;
    *(uint8_t*)0x7fff001fef9a = t361;
    *(uint8_t*)0x7fff001fef99 = t362;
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
    *(uint8_t*)0x7fff001fefb7 = t363;
    *(uint8_t*)0x7fff001fefb6 = t364;
    *(uint8_t*)0x7fff001fefb5 = t365;
    *(uint8_t*)0x7fff001fefb4 = t366;
    *(uint8_t*)0x7fff001fefb3 = t367;
    *(uint8_t*)0x7fff001fefb2 = t368;
    *(uint8_t*)0x7fff001fefb1 = t369;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404653ed: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415dc942: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415dc953: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421e060e: push rbp
    *(uint8_t*)0x7fff001fee37 = t342;
    *(uint8_t*)0x7fff001fee36 = t343;
    *(uint8_t*)0x7fff001fee35 = t344;
    *(uint8_t*)0x7fff001fee34 = t345;
    *(uint8_t*)0x7fff001fee33 = t346;
    *(uint8_t*)0x7fff001fee32 = t347;
    *(uint8_t*)0x7fff001fee31 = t348;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421e062d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa80c7f107ec0b57d;

    // 0x1421e0633: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2811;

    // 0x1421e0646: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8de56207a789742e;

    // 0x1421e064c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2841;

    // 0x1421e0665: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa80c7f107ec0b57e;

    // 0x1421e0671: lea eax, [r8 + 0x70]
    *(bytes<0>*)<sym> = t370;

    // 0x1421e067b: mov ecx, r8d
    *(bytes<0>*)<sym> = t371;

    // 0x1421e067e: and ecx, ebx
    *(bytes<0>*)<sym> = t372;

    // 0x1421e0680: and eax, ebx
    *(bytes<0>*)<sym> = t373;

    // 0x1421e0686: mov edx, edi
    *(bytes<0>*)<sym> = t374;

    // 0x1421e0688: and edx, ebx
    *(bytes<0>*)<sym> = t375;

    // 0x1421e068a: cmp eax, ecx
    *(bytes<0>*)<sym> = t376;

    // 0x1421e068c: mov ecx, edi
    *(bytes<0>*)<sym> = t374;

    // 0x1421e068e: adc ecx, 0
    *(bytes<0>*)<sym> = t377;

    // 0x1421e06a2: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2957;

    // 0x1421e06a9: and esi, ebx
    *(bytes<0>*)<sym> = t378;

    // 0x1421e06af: cmp esi, edx
    *(bytes<0>*)<sym> = t379;

    // 0x1421e06b1: mov ecx, r14d
    *(bytes<0>*)<sym> = t380;

    // 0x1421e06b7: movzx ecx, cl
    *(bytes<0>*)<sym> = t381;
    *(bytes<0>*)<sym> = t382;

    // 0x1421e06d4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3033;

    // 0x1421e070f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3096;

    // 0x1421e0738: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3136;

    // 0x1421e0744: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xad;
    *(uint8_t*)0x7fff001fed96 = 0x35;
    *(uint8_t*)0x7fff001fed95 = 0x80;
    *(uint8_t*)0x7fff001fed94 = 0x1a;
    *(uint8_t*)0x7fff001fed93 = 0xa;
    *(uint8_t*)0x7fff001fed92 = 0x46;
    *(uint8_t*)0x7fff001fed91 = 0xaa;
    *(uint64_t*)0x7fff001fed90 = v3159;

    // 0x1421e0750: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t383;
    *(uint8_t*)0x7fff001fedae = t384;
    *(uint8_t*)0x7fff001fedad = t385;
    *(uint8_t*)0x7fff001fedac = t386;
    *(uint8_t*)0x7fff001fedab = t387;
    *(uint8_t*)0x7fff001fedaa = t388;
    *(uint8_t*)0x7fff001feda9 = t389;
    *(uint64_t*)0x7fff001feda8 = v3172;

    // 0x1421e075c: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t390;
    *(uint8_t*)0x7fff001fed56 = t391;
    *(uint8_t*)0x7fff001fed55 = t392;
    *(uint8_t*)0x7fff001fed54 = t393;
    *(uint8_t*)0x7fff001fed53 = t394;
    *(uint8_t*)0x7fff001fed52 = t395;
    *(uint8_t*)0x7fff001fed51 = t396;
    *(uint64_t*)0x7fff001fed50 = v3185;

    // 0x1421e0768: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3198;

    // 0x1421e0771: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t397;
    *(uint8_t*)0x7fff001fedf6 = t398;
    *(uint8_t*)0x7fff001fedf5 = t399;
    *(uint8_t*)0x7fff001fedf4 = t400;
    *(uint8_t*)0x7fff001fedf3 = t401;
    *(uint8_t*)0x7fff001fedf2 = t402;
    *(uint8_t*)0x7fff001fedf1 = t403;
    *(uint64_t*)0x7fff001fedf0 = v3211;

    // 0x1421e077d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t404;
    *(uint8_t*)0x7fff001fedd6 = t405;
    *(uint8_t*)0x7fff001fedd5 = t406;
    *(uint8_t*)0x7fff001fedd4 = t407;
    *(uint8_t*)0x7fff001fedd3 = t408;
    *(uint8_t*)0x7fff001fedd2 = t409;
    *(uint8_t*)0x7fff001fedd1 = t410;
    *(uint64_t*)0x7fff001fedd0 = v3224;

    // 0x1421e0789: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t411;
    *(uint8_t*)0x7fff001fed4e = t412;
    *(uint8_t*)0x7fff001fed4d = t413;
    *(uint8_t*)0x7fff001fed4c = t414;
    *(uint8_t*)0x7fff001fed4b = t415;
    *(uint8_t*)0x7fff001fed4a = t416;
    *(uint8_t*)0x7fff001fed49 = t417;
    *(uint64_t*)0x7fff001fed48 = v3237;

    // 0x1421e0798: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t418;
    *(uint8_t*)0x7fff001fed46 = t419;
    *(uint8_t*)0x7fff001fed45 = t420;
    *(uint8_t*)0x7fff001fed44 = t421;
    *(uint8_t*)0x7fff001fed43 = t422;
    *(uint8_t*)0x7fff001fed42 = t423;
    *(uint8_t*)0x7fff001fed41 = t424;
    *(uint64_t*)0x7fff001fed40 = v3250;

    // 0x1421e079f: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x77 = 0x0;
    *(uint8_t*)0x76 = 0x0;
    *(uint8_t*)0x75 = 0x0;
    *(uint8_t*)0x74 = 0x1;
    *(uint8_t*)0x73 = 0x40;
    *(uint8_t*)0x72 = 0x1d;
    *(uint8_t*)0x71 = 0x48;
    *(uint64_t*)0x70 = v3119;

    // 0x1421e07a8: lea ecx, [r8 + rdx]
    *(bytes<0>*)<sym> = t425;

    // 0x1421e07b1: and ecx, esi
    *(bytes<0>*)<sym> = t426;

    // 0x1421e07b6: cmp ecx, edx
    *(bytes<0>*)<sym> = t427;

    // 0x1421e07bc: lea edx, [r9 + rdi]
    *(bytes<0>*)<sym> = t428;

    // 0x1421e07ca: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t429;

    // 0x1421e07d9: movzx edx, r9b
    *(bytes<0>*)<sym> = t430;
    *(bytes<0>*)<sym> = t431;

    // 0x1421e080f: mov qword ptr [r9 + rcx], rax
    *(uint8_t*)0x87 = 0x0;
    *(uint8_t*)0x86 = 0x0;
    *(uint8_t*)0x85 = 0x0;
    *(uint8_t*)0x84 = 0x1;
    *(uint8_t*)0x83 = 0x40;
    *(uint8_t*)0x82 = 0x1d;
    *(uint8_t*)0x81 = 0x48;
    *(uint64_t*)0x80 = v3119;

    // 0x1421e0818: lea eax, [r8 + rcx]
    *(bytes<0>*)<sym> = t432;

    // 0x1421e0821: and eax, edx
    *(bytes<0>*)<sym> = t433;

    // 0x1421e0825: cmp eax, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x1421e082a: lea ecx, [rdx + rdi]
    *(bytes<0>*)<sym> = t435;

    // 0x1421e0837: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t436;

    // 0x1421e0845: movzx ecx, dl
    *(bytes<0>*)<sym> = t437;
    *(bytes<0>*)<sym> = t438;

    // 0x1421e088d: mov qword ptr [rdx + rax], r9
    *(uint8_t*)0xe7 = 0x0;
    *(uint8_t*)0xe6 = 0x0;
    *(uint8_t*)0xe5 = 0x0;
    *(uint8_t*)0xe4 = 0x1;
    *(uint8_t*)0xe3 = 0x40;
    *(uint8_t*)0xe2 = 0x1d;
    *(uint8_t*)0xe1 = 0x49;
    *(uint64_t*)0xe0 = v3596;

    // 0x1421e0891: lea eax, [r8 + 0x68]
    *(bytes<0>*)<sym> = t439;

    // 0x1421e089a: and eax, ecx
    *(bytes<0>*)<sym> = t440;

    // 0x1421e089e: cmp eax, 0x68
    *(bytes<0>*)<sym> = t441;

    // 0x1421e08a4: add edi, ecx
    *(bytes<0>*)<sym> = t442;

    // 0x1421e08b0: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t443;

    // 0x1421e08be: movzx ecx, cl
    *(bytes<0>*)<sym> = t444;
    *(bytes<0>*)<sym> = t445;

    // 0x1421e090c: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x6f = 0x0;
    *(uint8_t*)0x6e = 0x0;
    *(uint8_t*)0x6d = 0x0;
    *(uint8_t*)0x6c = 0x1;
    *(uint8_t*)0x6b = 0x40;
    *(uint8_t*)0x6a = 0x1d;
    *(uint8_t*)0x69 = 0x67;
    *(uint64_t*)0x68 = v3784;

    // 0x1421e0952: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3792;

    // 0x1421e0967: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = v1135;
    *(uint8_t*)0x7fff001fedfe = v1133;
    *(uint8_t*)0x7fff001fedfd = v1131;
    *(uint8_t*)0x7fff001fedfc = v1129;
    *(uint8_t*)0x7fff001fedfb = v1127;
    *(uint8_t*)0x7fff001fedfa = v1125;
    *(uint8_t*)0x7fff001fedf9 = v1123;
    *(uint64_t*)0x7fff001fedf8 = v3913;

    // 0x1421e09e8: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4057;

    // 0x1421e09f9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x86;
    *(uint8_t*)0x7fff001fed5e = 0xb5;
    *(uint8_t*)0x7fff001fed5d = 0xe1;
    *(uint8_t*)0x7fff001fed5c = 0x13;
    *(uint8_t*)0x7fff001fed5b = 0x20;
    *(uint8_t*)0x7fff001fed5a = 0x30;
    *(uint8_t*)0x7fff001fed59 = 0xf3;
    *(uint64_t*)0x7fff001fed58 = v4077;

    // 0x1421e0a07: movdqu xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint8_t*)0x7fff001fed78 = 0xff;
    *(uint8_t*)0x7fff001fed77 = 0x79;
    *(uint8_t*)0x7fff001fed76 = 0x25;
    *(uint8_t*)0x7fff001fed75 = 0xe6;
    *(uint8_t*)0x7fff001fed74 = 0x4b;
    *(uint128_t*)0x7fff001fed70 = 0xffffffffffffffff7925e64b20ceed2c;

    // 0x1421e0a3d: mov dword ptr [rax + r13], ecx
    *(uint8_t*)0x7fff001fed73 = 0x20;
    *(uint8_t*)0x7fff001fed72 = 0x4e;
    *(uint8_t*)0x7fff001fed71 = 0xf3;
    *(uint32_t*)0x7fff001fed70 = 0x204ef31c;

    // 0x1421e0a4e: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x1421e0a73: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t446;
    *(uint8_t*)0x7fff001fedb6 = t447;
    *(uint8_t*)0x7fff001fedb5 = t448;
    *(uint8_t*)0x7fff001fedb4 = t449;
    *(uint8_t*)0x7fff001fedb3 = t450;
    *(uint8_t*)0x7fff001fedb2 = t451;
    *(uint8_t*)0x7fff001fedb1 = t452;
    *(uint64_t*)0x7fff001fedb0 = v4236;

    // 0x1421e0a93: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4290;

    // 0x1421e0ac1: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4375;

    // 0x1421e0ace: mov eax, r13d
    *(bytes<0>*)<sym> = t453;

    // 0x1421e0ad1: and eax, ecx
    *(bytes<0>*)<sym> = t454;

    // 0x1421e0ad3: add eax, eax
    *(bytes<0>*)<sym> = t455;

    // 0x1421e0ad5: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t456;

    // 0x1421e0ade: and edx, esi
    *(bytes<0>*)<sym> = t457;

    // 0x1421e0ae0: neg eax
    *(bytes<0>*)<sym> = t458;

    // 0x1421e0ae2: add eax, r13d
    *(bytes<0>*)<sym> = t459;

    // 0x1421e0ae5: add eax, 0x2ce03a9
    *(bytes<0>*)<sym> = t460;

    // 0x1421e0aea: and eax, esi
    *(bytes<0>*)<sym> = t461;

    // 0x1421e0af3: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1421e0afe: and r13d, 0xe820a
    *(bytes<0>*)<sym> = t462;

    // 0x1421e0b08: cmp edx, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x1421e0b11: cmp eax, edx
    *(bytes<0>*)<sym> = t464;

    // 0x1421e0b17: add esi, r15d
    *(bytes<0>*)<sym> = t465;

    // 0x1421e0b1a: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t466;
    *(uint8_t*)0x7fff001fedc6 = t467;
    *(uint8_t*)0x7fff001fedc5 = t468;
    *(uint8_t*)0x7fff001fedc4 = t469;
    *(uint8_t*)0x7fff001fedc3 = t470;
    *(uint8_t*)0x7fff001fedc2 = t471;
    *(uint8_t*)0x7fff001fedc1 = t472;
    *(uint64_t*)0x7fff001fedc0 = v4536;

    // 0x1421e0b23: add ecx, esi
    *(bytes<0>*)<sym> = t473;

    // 0x1421e0b27: sub ecx, r13d
    *(bytes<0>*)<sym> = t474;

    // 0x1421e0b2a: sub ecx, r12d
    *(bytes<0>*)<sym> = t475;

    // 0x1421e0b4d: and edx, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x1421e0b4f: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = t477;
    *(uint8_t*)0x7fff001fedca = t478;
    *(uint8_t*)0x7fff001fedc9 = t479;
    *(uint32_t*)0x7fff001fedc8 = v4629;

    // 0x1421e0b52: and ebx, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x1421e0b99: add edi, r10d
    *(bytes<0>*)<sym> = t481;

    // 0x1421e0b9c: and edi, r11d
    *(bytes<0>*)<sym> = t482;

    // 0x1421e0ba2: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t483;
    *(uint8_t*)0x7fff001fee26 = t484;
    *(uint8_t*)0x7fff001fee25 = t485;
    *(uint8_t*)0x7fff001fee24 = t486;
    *(uint8_t*)0x7fff001fee23 = t487;
    *(uint8_t*)0x7fff001fee22 = t488;
    *(uint8_t*)0x7fff001fee21 = t489;
    *(uint64_t*)0x7fff001fee20 = v4728;

    // 0x1421e0ba8: cmp r11d, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x1421e0baf: imul r10d, r14d, 0x142
    *(bytes<0>*)<sym> = t491;

    // 0x1421e0bb6: imul eax, eax, 0x8a8519
    *(bytes<0>*)<sym> = t492;

    // 0x1421e0bbc: add eax, r10d
    *(bytes<0>*)<sym> = t493;

    // 0x1421e0bc3: add ecx, eax
    *(bytes<0>*)<sym> = t494;

    // 0x1421e0bc9: add esi, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x1421e0bd5: cmp r9, r8
    *(bytes<0>*)<sym> = t496;

    // 0x1421e0bdc: cmp rdx, r8
    *(bytes<0>*)<sym> = t497;

    // 0x1421e0bdf: adc r14d, esi
    *(bytes<0>*)<sym> = t498;

    // 0x1421e0be5: shr r9d, 0x1a
    *(bytes<0>*)<sym> = t499;

    // 0x1421e0c0e: cmp ecx, r8d
    *(bytes<0>*)<sym> = t500;

    // 0x1421e0c15: test dword ptr [rbp - 0x70], 0xfffffff
    *(bytes<0>*)<sym> = t501;

    // 0x1421e0c26: or r13d, r12d
    *(bytes<0>*)<sym> = t502;

    // 0x1421e0c30: cmp ebx, ecx
    *(bytes<0>*)<sym> = t503;

    // 0x1421e0c48: movzx edx, dl
    *(bytes<0>*)<sym> = t504;
    *(bytes<0>*)<sym> = t505;

    // 0x1421e0c4b: lea ecx, [r9 + rdx*4]
    *(bytes<0>*)<sym> = t506;

    // 0x1421e0c4f: and ecx, 0x3ff
    *(bytes<0>*)<sym> = t507;

    // 0x1421e0c55: imul ecx, ecx, 0x7f6d3c7
    *(bytes<0>*)<sym> = t508;

    // 0x1421e0c5b: add ecx, r14d
    *(bytes<0>*)<sym> = t509;

    // 0x1421e0c60: shl edx, 0x1a
    *(bytes<0>*)<sym> = t510;

    // 0x1421e0c63: add eax, edi
    *(bytes<0>*)<sym> = t511;

    // 0x1421e0c65: add eax, edx
    *(bytes<0>*)<sym> = t512;

    // 0x1421e0c6c: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t513;

    // 0x1421e0c74: and ebx, esi
    *(bytes<0>*)<sym> = t514;

    // 0x1421e0c81: shr ecx, 2
    *(bytes<0>*)<sym> = t515;

    // 0x1421e0c84: cmp ebx, edx
    *(bytes<0>*)<sym> = t516;

    // 0x1421e0c89: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t517;

    // 0x1421e0cae: movzx eax, dil
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x1421e0cd7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t520;
    *(uint8_t*)0x7fff001fee26 = t521;
    *(uint8_t*)0x7fff001fee25 = t522;
    *(uint8_t*)0x7fff001fee24 = t523;
    *(uint8_t*)0x7fff001fee23 = t524;
    *(uint8_t*)0x7fff001fee22 = t525;
    *(uint8_t*)0x7fff001fee21 = t526;
    *(uint64_t*)0x7fff001fee20 = v5183;

    // 0x1421e0d01: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x140328ecf = t527;
    *(uint8_t*)0x140328ece = t528;
    *(uint8_t*)0x140328ecd = t529;
    *(uint8_t*)0x140328ecc = t530;
    *(uint8_t*)0x140328ecb = t531;
    *(uint8_t*)0x140328eca = t532;
    *(uint8_t*)0x140328ec9 = t533;
    *(uint64_t*)0x140328ec8 = v5248;

    // 0x1421e0dd0: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x16;
    *(uint8_t*)0x7fff001ff009 = 0x40;
    *(uint64_t*)0x7fff001ff008 = v5476;

    // 0x1421e0eef: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v5801;

    // 0x1421e0f42: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd78df54c6a8806ce;

    // 0x1421e0f4f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5917;

    // 0x1421e1061: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6230;

    // 0x1421e10bf: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5997;

    // 0x1421e10c9: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6262;

    // 0x1421e1103: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v6424;

    // 0x1421e110b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6442;

    // 0x1421e1113: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6457;

    // 0x1421e1183: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0xffe26380;

    // 0x1421e119a: cmp eax, edx
    *(bytes<0>*)<sym> = 0xfffc4e2c;

    // 0x1421e11a0: cmp r11d, 1
    *(bytes<0>*)<sym> = 0x1d9c7f;

    // 0x1421e11aa: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x181858;

    // 0x1421e12e7: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf5fe38611684a83a;

    // 0x1421e1408: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7384;

    // 0x1421e1421: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7412;

    // 0x1421e14a1: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0xd2;
    *(uint8_t*)0x7fff001fee06 = 0xb2;
    *(uint8_t*)0x7fff001fee05 = 0x77;
    *(uint8_t*)0x7fff001fee04 = 0xf1;
    *(uint8_t*)0x7fff001fee03 = 0x1b;
    *(uint8_t*)0x7fff001fee02 = 0x80;
    *(uint8_t*)0x7fff001fee01 = 0xfe;
    *(uint64_t*)0x7fff001fee00 = v7588;

    // 0x1421e1551: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v7759;

    // 0x1421e1566: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7784;

    // 0x1421e1581: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7817;

    // 0x1421e15a0: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7854;

    // 0x1421e15bb: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7889;

    // 0x1421e1633: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = 0xd2;
    *(uint8_t*)0x7fff001fee46 = 0xb2;
    *(uint8_t*)0x7fff001fee45 = 0x77;
    *(uint8_t*)0x7fff001fee44 = 0xf1;
    *(uint8_t*)0x7fff001fee43 = 0x1b;
    *(uint8_t*)0x7fff001fee42 = 0x80;
    *(uint8_t*)0x7fff001fee41 = 0xfe;
    *(uint64_t*)0x7fff001fee40 = v8033;

    // 0x1421e1636: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x6f;
    *(uint8_t*)0x7fff001fee4e = 0xcb;
    *(uint8_t*)0x7fff001fee4d = 0x94;
    *(uint8_t*)0x7fff001fee4c = 0x74;
    *(uint8_t*)0x7fff001fee4b = 0x39;
    *(uint8_t*)0x7fff001fee4a = 0x1d;
    *(uint8_t*)0x7fff001fee49 = 0xa4;
    *(uint64_t*)0x7fff001fee48 = v8023;

    // 0x1421e1654: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xf7;
    *(uint8_t*)0x7fff001fee1e = 0x69;
    *(uint8_t*)0x7fff001fee1d = 0xbf;
    *(uint8_t*)0x7fff001fee1c = 0x2e;
    *(uint8_t*)0x7fff001fee1b = 0x82;
    *(uint8_t*)0x7fff001fee1a = 0x6f;
    *(uint8_t*)0x7fff001fee19 = 0x43;
    *(uint64_t*)0x7fff001fee18 = v8068;

    // 0x1421e1693: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t534;
    *(uint8_t*)0x7fff001fee26 = t535;
    *(uint8_t*)0x7fff001fee25 = t536;
    *(uint8_t*)0x7fff001fee24 = t537;
    *(uint8_t*)0x7fff001fee23 = t538;
    *(uint8_t*)0x7fff001fee22 = t539;
    *(uint8_t*)0x7fff001fee21 = t540;
    *(uint64_t*)0x7fff001fee20 = v8130;

    // 0x1421e16d1: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0xa0;
    *(uint8_t*)0x7fff001fee2e = 0xb6;
    *(uint8_t*)0x7fff001fee2d = 0x46;
    *(uint8_t*)0x7fff001fee2c = 0x45;
    *(uint8_t*)0x7fff001fee2b = 0xad;
    *(uint8_t*)0x7fff001fee2a = 0x87;
    *(uint8_t*)0x7fff001fee29 = 0xab;
    *(uint64_t*)0x7fff001fee28 = v8223;

    // 0x1421e16ed: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8263;

    // 0x1421e173f: mov qword ptr [r11 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t541;
    *(uint8_t*)0x7fff001fee76 = t542;
    *(uint8_t*)0x7fff001fee75 = t543;
    *(uint8_t*)0x7fff001fee74 = t544;
    *(uint8_t*)0x7fff001fee73 = t545;
    *(uint8_t*)0x7fff001fee72 = t546;
    *(uint8_t*)0x7fff001fee71 = t547;
    *(uint64_t*)0x7fff001fee70 = v8336;

    // 0x1421e176e: mov qword ptr [r11 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t548;
    *(uint8_t*)0x7fff001fef36 = t549;
    *(uint8_t*)0x7fff001fef35 = t550;
    *(uint8_t*)0x7fff001fef34 = t551;
    *(uint8_t*)0x7fff001fef33 = t552;
    *(uint8_t*)0x7fff001fef32 = t553;
    *(uint8_t*)0x7fff001fef31 = t554;
    *(uint64_t*)0x7fff001fef30 = v8425;

    // 0x1421e17b5: mov qword ptr [r11 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t555;
    *(uint8_t*)0x7fff001fef9e = t556;
    *(uint8_t*)0x7fff001fef9d = t557;
    *(uint8_t*)0x7fff001fef9c = t558;
    *(uint8_t*)0x7fff001fef9b = t559;
    *(uint8_t*)0x7fff001fef9a = t560;
    *(uint8_t*)0x7fff001fef99 = t561;
    *(uint64_t*)0x7fff001fef98 = v8525;

    // 0x1421e1814: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t562;
    *(uint8_t*)0x7fff001fefb6 = t563;
    *(uint8_t*)0x7fff001fefb5 = t564;
    *(uint8_t*)0x7fff001fefb4 = t565;
    *(uint8_t*)0x7fff001fefb3 = t566;
    *(uint8_t*)0x7fff001fefb2 = t567;
    *(uint8_t*)0x7fff001fefb1 = t568;
    *(uint64_t*)0x7fff001fefb0 = v8614;

    // 0x1421e1837: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8653;

    // 0x140491323: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x140491328;

    // 0x140491330: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x140491334;

    // 0x140164052: push r15
    *(uint8_t*)0x7fff001feff7 = t569;
    *(uint8_t*)0x7fff001feff6 = t570;
    *(uint8_t*)0x7fff001feff5 = t571;
    *(uint8_t*)0x7fff001feff4 = t572;
    *(uint8_t*)0x7fff001feff3 = t573;
    *(uint8_t*)0x7fff001feff2 = t574;
    *(uint8_t*)0x7fff001feff1 = t575;
    *(uint64_t*)0x7fff001feff0 = v8832;

    // 0x140164054: push r14
    *(uint8_t*)0x7fff001fefef = t576;
    *(uint8_t*)0x7fff001fefee = t577;
    *(uint8_t*)0x7fff001fefed = t578;
    *(uint8_t*)0x7fff001fefec = t579;
    *(uint8_t*)0x7fff001fefeb = t580;
    *(uint8_t*)0x7fff001fefea = t581;
    *(uint8_t*)0x7fff001fefe9 = t582;
    *(uint64_t*)0x7fff001fefe8 = v8808;

    // 0x140164056: push r13
    *(uint8_t*)0x7fff001fefe7 = t583;
    *(uint8_t*)0x7fff001fefe6 = t584;
    *(uint8_t*)0x7fff001fefe5 = t585;
    *(uint8_t*)0x7fff001fefe4 = t586;
    *(uint8_t*)0x7fff001fefe3 = t587;
    *(uint8_t*)0x7fff001fefe2 = t588;
    *(uint8_t*)0x7fff001fefe1 = t589;
    *(uint64_t*)0x7fff001fefe0 = v8830;

    // 0x140164058: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8806;

    // 0x14016405a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t590;
    *(uint8_t*)0x7fff001fefd6 = t591;
    *(uint8_t*)0x7fff001fefd5 = t592;
    *(uint8_t*)0x7fff001fefd4 = t593;
    *(uint8_t*)0x7fff001fefd3 = t594;
    *(uint8_t*)0x7fff001fefd2 = t595;
    *(uint8_t*)0x7fff001fefd1 = t596;
    *(uint64_t*)0x7fff001fefd0 = v8816;

    // 0x14016405b: push rdi
    *(uint8_t*)0x7fff001fefcf = t597;
    *(uint8_t*)0x7fff001fefce = t598;
    *(uint8_t*)0x7fff001fefcd = t599;
    *(uint8_t*)0x7fff001fefcc = t600;
    *(uint8_t*)0x7fff001fefcb = t601;
    *(uint8_t*)0x7fff001fefca = t602;
    *(uint8_t*)0x7fff001fefc9 = t603;
    *(uint64_t*)0x7fff001fefc8 = v8848;

    // 0x14016405c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t604;
    *(uint8_t*)0x7fff001fefc6 = t605;
    *(uint8_t*)0x7fff001fefc5 = t606;
    *(uint8_t*)0x7fff001fefc4 = t607;
    *(uint8_t*)0x7fff001fefc3 = t608;
    *(uint8_t*)0x7fff001fefc2 = t609;
    *(uint8_t*)0x7fff001fefc1 = t610;
    *(uint64_t*)0x7fff001fefc0 = v8838;

    // 0x14016405d: push rbx
    *(uint8_t*)0x7fff001fefbf = t611;
    *(uint8_t*)0x7fff001fefbe = t612;
    *(uint8_t*)0x7fff001fefbd = t613;
    *(uint8_t*)0x7fff001fefbc = t614;
    *(uint8_t*)0x7fff001fefbb = t615;
    *(uint8_t*)0x7fff001fefba = t616;
    *(uint8_t*)0x7fff001fefb9 = t617;
    *(uint64_t*)0x7fff001fefb8 = v8846;

    // 0x1401640b7: mov dword ptr [rdx + rcx], r12d
    *(uint8_t*)0x140331e33 = 0x0;
    *(uint8_t*)0x140331e32 = 0x0;
    *(uint8_t*)0x140331e31 = 0x0;
    *(uint8_t*)0x140331e30 = 0x1;
    *(uint32_t*)0x140331e30 = 0x1;

    // 0x1401640d6: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x140331e3f = 0x0;
    *(uint8_t*)0x140331e3e = 0x0;
    *(uint8_t*)0x140331e3d = 0x0;
    *(uint8_t*)0x140331e3c = 0x0;
    *(uint8_t*)0x140331e3b = 0x0;
    *(uint8_t*)0x140331e3a = 0x0;
    *(uint8_t*)0x140331e39 = 0x0;
    *(uint64_t*)0x140331e38 = v9081;

    // 0x1401640f2: mov dword ptr [rdx + rcx], r8d
    *(uint8_t*)0x140331e43 = 0x0;
    *(uint8_t*)0x140331e42 = 0x0;
    *(uint8_t*)0x140331e41 = 0x0;
    *(uint8_t*)0x140331e40 = 0x0;
    *(uint32_t*)0x140331e40 = 0x0;

    // 0x140164104: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x79;
    *(uint8_t*)0x7fff001fefb6 = 0x46;
    *(uint8_t*)0x7fff001fefb5 = 0xa3;
    *(uint8_t*)0x7fff001fefb4 = 0xec;
    *(uint8_t*)0x7fff001fefb3 = 0x9e;
    *(uint8_t*)0x7fff001fefb2 = 0xba;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9124;

    // 0x14016417e: call rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x16;
    *(uint8_t*)0x7fff001fef89 = 0x41;
    *(uint64_t*)0x7fff001fef88 = 0x140164180;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef87 = 0x2d;
    *(uint8_t*)0x7fff001fef86 = 0x34;
    *(uint8_t*)0x7fff001fef85 = 0x25;
    *(uint8_t*)0x7fff001fef84 = 0xd5;
    *(uint8_t*)0x7fff001fef83 = 0x58;
    *(uint8_t*)0x7fff001fef82 = 0xa3;
    *(uint8_t*)0x7fff001fef81 = 0xf9;
    *(uint64_t*)0x7fff001fef80 = v9024;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef7f = t590;
    *(uint8_t*)0x7fff001fef7e = t591;
    *(uint8_t*)0x7fff001fef7d = t592;
    *(uint8_t*)0x7fff001fef7c = t593;
    *(uint8_t*)0x7fff001fef7b = t594;
    *(uint8_t*)0x7fff001fef7a = t595;
    *(uint8_t*)0x7fff001fef79 = t596;
    *(uint64_t*)0x7fff001fef78 = v8816;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef77 = 0x6e;
    *(uint8_t*)0x7fff001fef76 = 0xe;
    *(uint8_t*)0x7fff001fef75 = 0xf6;
    *(uint8_t*)0x7fff001fef74 = 0x51;
    *(uint8_t*)0x7fff001fef73 = 0x5c;
    *(uint8_t*)0x7fff001fef72 = 0x70;
    *(uint8_t*)0x7fff001fef71 = 0x10;
    *(uint64_t*)0x7fff001fef70 = v9184;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0xff;
    *(uint8_t*)0x7fff001fef6c = 0xff;
    *(uint8_t*)0x7fff001fef6b = 0xff;
    *(uint8_t*)0x7fff001fef6a = 0xff;
    *(uint8_t*)0x7fff001fef69 = 0xff;
    *(uint64_t*)0x7fff001fef68 = v9191;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x15;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fef37 = 0x6e;
    *(uint8_t*)0x7fff001fef36 = 0xe;
    *(uint8_t*)0x7fff001fef35 = 0xf6;
    *(uint8_t*)0x7fff001fef34 = 0x51;
    *(uint8_t*)0x7fff001fef33 = 0x5c;
    *(uint8_t*)0x7fff001fef32 = 0x70;
    *(uint8_t*)0x7fff001fef31 = 0x10;
    *(uint64_t*)0x7fff001fef30 = v9295;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v9332;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef27 = 0x16;
    *(uint8_t*)0x7fff001fef26 = 0xe1;
    *(uint8_t*)0x7fff001fef25 = 0x72;
    *(uint8_t*)0x7fff001fef24 = 0x3a;
    *(uint8_t*)0x7fff001fef23 = 0xc;
    *(uint8_t*)0x7fff001fef22 = 0x47;
    *(uint8_t*)0x7fff001fef21 = 0x6b;
    *(uint64_t*)0x7fff001fef20 = v9345;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
