# Devirtualized pseudocode — chain driver_1403d165f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d165f` |
| seed | `0xce56ada7174a8943` |
| insns_emulated | `3279` |
| expected_insns | `723` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4650545b62922efa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 694 |
| raw mem_writes | 5938 |
| stmts after lifting | 1728 |
| constant-only writes before fold | 845 |
| constant-only writes after fold  | 845 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 371 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x4650545b62921b7e
   rcx = 0x14020d9fe
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4650545b62922efc
```

## CSE common sub-expressions

```
    t1 = (v3590 ^ v3588)
    t2 = (v3592 * v3588)
    t3 = (v3603 >> 0x3c)
    t4 = (v3612 >> 0x20)
    t5 = (v3614 >> (zext<64>(extract<7:0>(v3605)) & 0x3f))
    t6 = (v3621 ^ v3599)
    t7 = (v3637 ^ v3635)
    t8 = (v3639 * v3635)
    t9 = (v3650 >> 0x3c)
   t10 = (v3659 >> 0x20)
   t11 = (v3661 >> (zext<64>(extract<7:0>(v3652)) & 0x3f))
   t12 = (v3628 * v3588)
   t13 = (v3668 ^ v3646)
   t14 = (v3679 * v3635)
   t15 = (v3686 ^ v3675)
   t16 = (v3699 ^ v3697)
   t17 = (v3712 * v3697)
   t18 = (v3723 >> 0x3c)
   t19 = (v3732 >> 0x20)
   t20 = (v3734 >> (zext<64>(extract<7:0>(v3725)) & 0x3f))
   t21 = (v3748 ^ v3690)
   t22 = (v3741 ^ v3719)
   t23 = (v3759 * v3697)
   t24 = (v3766 ^ v3675)
   t25 = (v3777 ^ v3770)
   t26 = (v3788 ^ v3786)
   t27 = (v3790 * v3786)
   t28 = (v3801 >> 0x3c)
   t29 = (v3810 >> 0x20)
   t30 = (v3812 >> (zext<64>(extract<7:0>(v3803)) & 0x3f))
   t31 = (v3819 ^ v3797)
   t32 = (v3826 * v3786)
   t33 = (v3833 ^ v3675)
   t34 = (v3844 ^ v3837)
   t35 = concat(0x0, ((v3858 == 1) ? 0x1 : 0x0))
   t36 = (v3879 ^ v3877)
   t37 = (v3881 * v3877)
   t38 = (v3892 >> 0x3c)
   t39 = (v3901 >> 0x20)
   t40 = (v3903 >> (zext<64>(extract<7:0>(v3894)) & 0x3f))
   t41 = (v3910 ^ v3888)
   t42 = (v3926 ^ v3924)
   t43 = (v3928 * v3924)
   t44 = (v3939 >> 0x3c)
   t45 = (v3948 >> 0x20)
   t46 = (v3950 >> (zext<64>(extract<7:0>(v3941)) & 0x3f))
   t47 = (v3917 * v3877)
   t48 = (v3957 ^ v3935)
   t49 = (v3968 * v3924)
   t50 = (v3975 ^ v3964)
   t51 = (v3988 ^ v3986)
   t52 = (v3990 * v3986)
   t53 = (v4001 >> 0x3c)
   t54 = (v4010 >> 0x20)
   t55 = (v4012 >> (zext<64>(extract<7:0>(v4003)) & 0x3f))
   t56 = (v4026 ^ v3979)
   t57 = (v4019 ^ v3997)
   t58 = (v4035 * v3986)
   t59 = (v4042 ^ v3964)
   t60 = (v4053 ^ v4046)
   t61 = (v4055 | v4028)
   t62 = (v4071 ^ v4069)
   t63 = (v4073 * v4069)
   t64 = (v4084 >> 0x3c)
   t65 = (v4093 >> 0x20)
   t66 = (v4095 >> (zext<64>(extract<7:0>(v4086)) & 0x3f))
   t67 = (v4102 ^ v4080)
   t68 = (v4109 * v4069)
   t69 = (v4116 ^ v3964)
   t70 = (v4127 ^ v4120)
   t71 = (v4129 | v4062)
   t72 = concat(0x0, ((v4161 == 1) ? 0x1 : 0x0))
   t73 = (v3853 | v3757)
   t74 = (v4242 | v3779)
   t75 = concat(0x0, ((v4256 == 0) ? 0x1 : 0x0))
   t76 = concat(0x0, (((v4256 == 0) ? 0x1 : 0x0) | 0x1))
   t77 = concat(0x0, ((((v4256 == 0) ? 0x1 : 0x0) | 0x1) & 0xcf))
   t78 = zext<?>(v4275)
   t79 = (v4296 * v4278)
   t80 = (v4319 ^ v4317)
   t81 = (v4323 * v4317)
   t82 = (v4334 >> 0x3c)
   t83 = (v4343 >> 0x20)
   t84 = (v4345 >> (zext<64>(extract<7:0>(v4336)) & 0x3f))
   t85 = (v4359 + v4298)
   t86 = (v4352 ^ v4330)
   t87 = (v4369 * v4317)
   t88 = (v4382 ^ v4380)
   t89 = (v4384 * v4380)
   t90 = (v4395 >> 0x3c)
   t91 = (v4404 >> 0x20)
   t92 = (v4406 >> (zext<64>(extract<7:0>(v4397)) & 0x3f))
   t93 = (v4413 ^ v4391)
   t94 = (v4420 * v4380)
   t95 = (v4427 ^ v4376)
   t96 = (v4321 ^ v4438)
   t97 = (v4442 * v4438)
   t98 = (v4453 >> 0x3c)
   t99 = (v4462 >> 0x20)
  t100 = (v4464 >> (zext<64>(extract<7:0>(v4455)) & 0x3f))
  t101 = (v4478 + v4431)
  t102 = (v4471 ^ v4449)
  t103 = (v4488 * v4438)
  t104 = (v4495 ^ v4376)
  t105 = (v4508 ^ v4506)
  t106 = (v4521 * v4506)
  t107 = (v4532 >> 0x3c)
  t108 = (v4541 >> 0x20)
  t109 = (v4543 >> (zext<64>(extract<7:0>(v4534)) & 0x3f))
  t110 = (v4557 ^ v4499)
  t111 = (v4550 ^ v4528)
  t112 = (v4566 * v4506)
  t113 = (v4361 * v2051)
  t114 = (v4573 ^ v4376)
  t115 = (v4599 ^ v4592)
  t116 = (v4601 | v4559)
  t117 = concat(0x0, ((v4620 == 1) ? 0x1 : 0x0))
  t118 = (v4626 ^ v4624)
  t119 = (v4628 * v4624)
  t120 = (v4639 >> 0x3c)
  t121 = (v4648 >> 0x20)
  t122 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
  t123 = (v4657 ^ v4635)
  t124 = (v4664 * v4624)
  t125 = (v4671 ^ v4376)
  t126 = concat(0x0, ((v4690 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v4696)
  t128 = (v4480 * v4697)
  t129 = (v4743 - v4715)
  t130 = (v3779 | v4249)
  t131 = concat(0xcc038dbc4a82af, ((v4762 == 1) ? 0x1 : 0x0))
  t132 = (v4777 ^ v4775)
  t133 = (v4779 * v4775)
  t134 = (v4790 >> 0x3c)
  t135 = (v4799 >> 0x20)
  t136 = (v4801 >> (zext<64>(extract<7:0>(v4792)) & 0x3f))
  t137 = (v4808 ^ v4786)
  t138 = (v4824 * v4775)
  t139 = (v4831 ^ v3675)
  t140 = (v4835 - v4853)
  t141 = (v4871 ^ v4869)
  t142 = (v4873 * v4869)
  t143 = (v4884 >> 0x3c)
  t144 = (v4893 >> 0x20)
  t145 = (v4895 >> (zext<64>(extract<7:0>(v4886)) & 0x3f))
  t146 = (v4909 + v4861)
  t147 = (v4923 - v4853)
  t148 = (v4902 ^ v4880)
  t149 = (v4941 * v4869)
  t150 = (v4948 ^ v3964)
  t151 = (v4976 - v4853)
  t152 = (v5002 + v4994)
  t153 = (v4853 + v5014)
  t154 = (v5051 + v5043)
  t155 = (v5117 * v5113)
  t156 = (v5105 + v5113)
  t157 = (v5127 * v5123)
  t158 = (v5133 * v3875)
  t159 = (v5105 + v5135)
  t160 = (v5139 - v5129)
  t161 = (v5119 + v5105)
  t162 = (v5149 - v5129)
  t163 = (v5167 - v5129)
  t164 = (v5123 - v5129)
  t165 = (v5129 + v5095)
  t166 = (v5285 + v5277)
  t167 = (v5320 * v5322)
  t168 = (v5328 + v5324)
  t169 = (v5330 * v5165)
  t170 = (v5353 * v3875)
  t171 = (v5355 * v5322)
  t172 = (v5359 + v5135)
  t173 = (v5404 * v5125)
  t174 = (v5436 - v5408)
  t175 = (v5408 + v5394)
  t176 = (v5396 - v5408)
  t177 = (v5545 * v5543)
  t178 = (v5543 - v5551)
  t179 = (v5406 * v5553)
  t180 = (v5551 + v5561)
  t181 = (v5584 - v5576)
  t182 = (v5547 - v5609)
  t183 = zext<?>(v5642)
  t184 = zext<?>(v5645)
  t185 = zext<?>(v5655)
  t186 = zext<?>(v5658)
  t187 = zext<?>(v5666)
  t188 = zext<?>(v5675)
  t189 = zext<?>(v5684)
  t190 = zext<?>(v5692)
  t191 = zext<?>(v5701)
  t192 = zext<?>(v5704)
  t193 = zext<?>(v5713)
  t194 = (v5721 >> 0x1f)
  t195 = zext<?>(v5730)
  t196 = zext<?>(v5733)
  t197 = (v5741 >> 0x1e)
  t198 = zext<?>(v5750)
  t199 = concat(0x0, (((~(v5767) & ~(v5771)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v5783)
  t201 = zext<?>(v5794)
  t202 = zext<?>(v5803)
  t203 = (v5804 << 0x1f)
  t204 = (v5714 | v5814)
  t205 = zext<?>(v5828)
  t206 = zext<?>(v5836)
  t207 = (v5846 >> 0x3e)
  t208 = (v5844 >> 0x3d)
  t209 = concat(extract<63:8>(v5855), (extract<7:0>(v5855) & 0x2))
  t210 = concat(extract<63:8>(v5814), (((~(v5871) & ~(v5875)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v5896)
  t212 = concat(0xeb1f571e3b1b41, ((v5902 == 1) ? 0x1 : 0x0))
  t213 = concat(0x0, ((((~(v5767) & ~(v5771)) == 1) ? 0x1 : 0x0) & ((v5902 == 1) ? 0x1 : 0x0)))
  t214 = concat(0x0, (((((~(v5767) & ~(v5771)) == 1) ? 0x1 : 0x0) & ((v5902 == 1) ? 0x1 : 0x0)) | (((~(v5871) & ~(v5875)) == 1) ? 0x1 : 0x0)))
  t215 = concat(0x0, ((((((~(v5767) & ~(v5771)) == 1) ? 0x1 : 0x0) & ((v5902 == 1) ? 0x1 : 0x0)) | (((~(v5871) & ~(v5875)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5855) & 0x2)))
  t216 = concat(extract<63:8>(v5848), (extract<7:0>(v5848) + zext<?>(v5929)))
  t217 = concat(extract<63:8>(v5848), ((extract<7:0>(v5848) + zext<?>(v5929)) - ((((((~(v5767) & ~(v5771)) == 1) ? 0x1 : 0x0) & ((v5902 == 1) ? 0x1 : 0x0)) | (((~(v5871) & ~(v5875)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5855) & 0x2))))
  t218 = (v6040 & v5821)
  t219 = concat(extract<63:8>(v5848), (((extract<7:0>(v5848) + zext<?>(v5929)) - ((((((~(v5767) & ~(v5771)) == 1) ? 0x1 : 0x0) & ((v5902 == 1) ? 0x1 : 0x0)) | (((~(v5871) & ~(v5875)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5855) & 0x2))) + 0x1))
  t220 = zext<?>(v6057)
  t221 = (v6058 << 0x3e)
  t222 = (v6042 - v6067)
  t223 = (v6069 + v6060)
  t224 = (v5553 - v6087)
  t225 = (v6170 - v6168)
  t226 = (v6180 + v6172)
  t227 = (v6168 + v5014)
  t228 = (v6200 + v6198)
  t229 = (v6233 * v6235)
  t230 = (v6241 * v6235)
  t231 = (v6247 + v6243)
  t232 = (v6269 + v6261)
  t233 = (v6291 + v6283)
  t234 = (v6313 + v6305)
  t235 = (v6237 + v3394)
  t236 = (v6367 + v6359)
  t237 = (v6369 + v5937)
  t238 = extract<63:56>(v2048)
  t239 = extract<55:48>(v2048)
  t240 = extract<47:40>(v2048)
  t241 = extract<39:32>(v2048)
  t242 = extract<31:24>(v2048)
  t243 = extract<23:16>(v2048)
  t244 = extract<15:8>(v2048)
  t245 = extract<63:56>(v2050)
  t246 = extract<55:48>(v2050)
  t247 = extract<47:40>(v2050)
  t248 = extract<39:32>(v2050)
  t249 = extract<31:24>(v2050)
  t250 = extract<23:16>(v2050)
  t251 = extract<15:8>(v2050)
  t252 = extract<63:56>(v2054)
  t253 = extract<55:48>(v2054)
  t254 = extract<47:40>(v2054)
  t255 = extract<39:32>(v2054)
  t256 = extract<31:24>(v2054)
  t257 = extract<23:16>(v2054)
  t258 = extract<15:8>(v2054)
  t259 = extract<63:56>(v2058)
  t260 = extract<55:48>(v2058)
  t261 = extract<47:40>(v2058)
  t262 = extract<39:32>(v2058)
  t263 = extract<31:24>(v2058)
  t264 = extract<23:16>(v2058)
  t265 = extract<15:8>(v2058)
  t266 = extract<63:56>(v2056)
  t267 = extract<55:48>(v2056)
  t268 = extract<47:40>(v2056)
  t269 = extract<39:32>(v2056)
  t270 = extract<31:24>(v2056)
  t271 = extract<23:16>(v2056)
  t272 = extract<15:8>(v2056)
  t273 = extract<63:56>(v2051)
  t274 = extract<55:48>(v2051)
  t275 = extract<47:40>(v2051)
  t276 = extract<39:32>(v2051)
  t277 = extract<31:24>(v2051)
  t278 = extract<23:16>(v2051)
  t279 = extract<15:8>(v2051)
  t280 = extract<63:56>(v2053)
  t281 = extract<55:48>(v2053)
  t282 = extract<47:40>(v2053)
  t283 = extract<39:32>(v2053)
  t284 = extract<31:24>(v2053)
  t285 = extract<23:16>(v2053)
  t286 = extract<15:8>(v2053)
  t287 = extract<63:56>(v2055)
  t288 = extract<55:48>(v2055)
  t289 = extract<47:40>(v2055)
  t290 = extract<39:32>(v2055)
  t291 = extract<31:24>(v2055)
  t292 = extract<23:16>(v2055)
  t293 = extract<15:8>(v2055)
  t294 = extract<63:56>(v2057)
  t295 = extract<55:48>(v2057)
  t296 = extract<47:40>(v2057)
  t297 = extract<39:32>(v2057)
  t298 = extract<31:24>(v2057)
  t299 = extract<23:16>(v2057)
  t300 = extract<15:8>(v2057)
  t301 = extract<63:56>(v2403)
  t302 = extract<55:48>(v2403)
  t303 = extract<47:40>(v2403)
  t304 = extract<39:32>(v2403)
  t305 = extract<31:24>(v2403)
  t306 = extract<23:16>(v2403)
  t307 = extract<15:8>(v2403)
  t308 = extract<63:56>(v2059)
  t309 = extract<55:48>(v2059)
  t310 = extract<47:40>(v2059)
  t311 = extract<39:32>(v2059)
  t312 = extract<31:24>(v2059)
  t313 = extract<23:16>(v2059)
  t314 = extract<15:8>(v2059)
  t315 = extract<63:56>(v2049)
  t316 = extract<55:48>(v2049)
  t317 = extract<47:40>(v2049)
  t318 = extract<39:32>(v2049)
  t319 = extract<31:24>(v2049)
  t320 = extract<23:16>(v2049)
  t321 = extract<15:8>(v2049)
  t322 = extract<63:56>(v3409)
  t323 = extract<55:48>(v3409)
  t324 = extract<47:40>(v3409)
  t325 = extract<39:32>(v3409)
  t326 = extract<31:24>(v3409)
  t327 = extract<23:16>(v3409)
  t328 = extract<15:8>(v3409)
  t329 = ((((v4256 == 0) ? 0x1 : 0x0) | 0x1) & 0xcf)
  t330 = zext<?>(v4274)
  t331 = extract<63:56>(v4278)
  t332 = extract<55:48>(v4278)
  t333 = extract<47:40>(v4278)
  t334 = extract<39:32>(v4278)
  t335 = extract<31:24>(v4275)
  t336 = extract<23:16>(v4275)
  t337 = extract<15:8>(v4275)
  t338 = extract<63:56>(v4440)
  t339 = extract<55:48>(v4440)
  t340 = extract<47:40>(v4440)
  t341 = extract<39:32>(v4440)
  t342 = extract<31:24>(v4440)
  t343 = extract<23:16>(v4440)
  t344 = extract<15:8>(v4440)
  t345 = extract<63:56>(v4577)
  t346 = extract<55:48>(v4577)
  t347 = extract<47:40>(v4577)
  t348 = extract<39:32>(v4577)
  t349 = extract<31:24>(v4577)
  t350 = extract<23:16>(v4577)
  t351 = extract<15:8>(v4577)
  t352 = (v4675 - v4682)
  t353 = (extract<31:0>(v4694) & extract<31:0>(v4622))
  t354 = extract<63:56>(v4697)
  t355 = extract<55:48>(v4697)
  t356 = extract<47:40>(v4697)
  t357 = extract<39:32>(v4697)
  t358 = extract<31:24>(v4696)
  t359 = extract<23:16>(v4696)
  t360 = extract<15:8>(v4696)
  t361 = extract<63:56>(v4835)
  t362 = extract<55:48>(v4835)
  t363 = extract<47:40>(v4835)
  t364 = extract<39:32>(v4835)
  t365 = extract<31:24>(v4835)
  t366 = extract<23:16>(v4835)
  t367 = extract<15:8>(v4835)
  t368 = extract<63:56>(v4952)
  t369 = extract<55:48>(v4952)
  t370 = extract<47:40>(v4952)
  t371 = extract<39:32>(v4952)
  t372 = extract<31:24>(v4952)
  t373 = extract<23:16>(v4952)
  t374 = extract<15:8>(v4952)
  t375 = extract<63:56>(v5067)
  t376 = extract<55:48>(v5067)
  t377 = extract<47:40>(v5067)
  t378 = extract<39:32>(v5067)
  t379 = extract<31:24>(v5067)
  t380 = extract<23:16>(v5067)
  t381 = extract<15:8>(v5067)
  t382 = extract<63:56>(v5301)
  t383 = extract<55:48>(v5301)
  t384 = extract<47:40>(v5301)
  t385 = extract<39:32>(v5301)
  t386 = extract<31:24>(v5301)
  t387 = extract<23:16>(v5301)
  t388 = extract<15:8>(v5301)
  t389 = extract<63:56>(v5338)
  t390 = extract<55:48>(v5338)
  t391 = extract<47:40>(v5338)
  t392 = extract<39:32>(v5338)
  t393 = extract<31:24>(v5338)
  t394 = extract<23:16>(v5338)
  t395 = extract<15:8>(v5338)
  t396 = extract<63:56>(v5363)
  t397 = extract<55:48>(v5363)
  t398 = extract<47:40>(v5363)
  t399 = extract<39:32>(v5363)
  t400 = extract<31:24>(v5363)
  t401 = extract<23:16>(v5363)
  t402 = extract<15:8>(v5363)
  t403 = extract<63:56>(v5561)
  t404 = extract<55:48>(v5561)
  t405 = extract<47:40>(v5561)
  t406 = extract<39:32>(v5561)
  t407 = extract<31:24>(v5561)
  t408 = extract<23:16>(v5561)
  t409 = extract<15:8>(v5561)
  t410 = extract<63:56>(v5609)
  t411 = extract<55:48>(v5609)
  t412 = extract<47:40>(v5609)
  t413 = extract<39:32>(v5609)
  t414 = extract<31:24>(v5609)
  t415 = extract<23:16>(v5609)
  t416 = extract<15:8>(v5609)
  t417 = extract<31:0>(v3875)
  t418 = (v5642 & 0x7fffffff)
  t419 = (v5655 & 0x3538ff11)
  t420 = (v5658 + v5658)
  t421 = (0x3538ff11 + extract<31:0>(v3875))
  t422 = (v5675 & 0x7fffffff)
  t423 = -(v5666)
  t424 = extract<31:0>((v3875 + v5693))
  t425 = (v5701 + 0x3538ff11)
  t426 = (v5704 & 0x7fffffff)
  t427 = extract<31:0>(v5723)
  t428 = (v5730 & 0x7fffffff)
  t429 = (extract<31:0>(v5743) & 0x4751d7c)
  t430 = (v5713 - v5684)
  t431 = (v5684 - v5645)
  t432 = ((extract<31:0>(v5723) + 0x23a8ebe) + zext<?>(v5777))
  t433 = (v5783 - v5750)
  t434 = (v5794 - extract<31:0>(v5773))
  t435 = (v5803 & 0x7fffffff)
  t436 = (v5783 & 0x7fffffff)
  t437 = (v5828 - v5836)
  t438 = (v5750 | extract<31:0>(v5773))
  t439 = (v5836 - v5733)
  t440 = extract<63:56>(v5937)
  t441 = extract<55:48>(v5937)
  t442 = extract<47:40>(v5937)
  t443 = extract<39:32>(v5937)
  t444 = extract<31:24>(v5937)
  t445 = extract<23:16>(v5937)
  t446 = extract<15:8>(v5937)
  t447 = extract<63:56>(v5950)
  t448 = extract<55:48>(v5950)
  t449 = extract<47:40>(v5950)
  t450 = extract<39:32>(v5950)
  t451 = extract<31:24>(v5950)
  t452 = extract<23:16>(v5950)
  t453 = extract<15:8>(v5950)
  t454 = extract<63:56>(v5963)
  t455 = extract<55:48>(v5963)
  t456 = extract<47:40>(v5963)
  t457 = extract<39:32>(v5963)
  t458 = extract<31:24>(v5963)
  t459 = extract<23:16>(v5963)
  t460 = extract<15:8>(v5963)
  t461 = extract<63:56>(v5976)
  t462 = extract<55:48>(v5976)
  t463 = extract<47:40>(v5976)
  t464 = extract<39:32>(v5976)
  t465 = extract<31:24>(v5976)
  t466 = extract<23:16>(v5976)
  t467 = extract<15:8>(v5976)
  t468 = extract<63:56>(v5989)
  t469 = extract<55:48>(v5989)
  t470 = extract<47:40>(v5989)
  t471 = extract<39:32>(v5989)
  t472 = extract<31:24>(v5989)
  t473 = extract<23:16>(v5989)
  t474 = extract<15:8>(v5989)
  t475 = extract<63:56>(v5486)
  t476 = extract<55:48>(v5486)
  t477 = extract<47:40>(v5486)
  t478 = extract<39:32>(v5486)
  t479 = extract<31:24>(v5486)
  t480 = extract<23:16>(v5486)
  t481 = extract<15:8>(v5486)
  t482 = extract<63:56>(v5535)
  t483 = extract<55:48>(v5535)
  t484 = extract<47:40>(v5535)
  t485 = extract<39:32>(v5535)
  t486 = extract<31:24>(v5535)
  t487 = extract<23:16>(v5535)
  t488 = extract<15:8>(v5535)
  t489 = (((extract<7:0>(v5848) + zext<?>(v5929)) - ((((((~(v5767) & ~(v5771)) == 1) ? 0x1 : 0x0) & ((v5902 == 1) ? 0x1 : 0x0)) | (((~(v5871) & ~(v5875)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5855) & 0x2))) + 0x1)
  t490 = zext<?>(v6056)
  t491 = extract<63:56>(v6149)
  t492 = extract<55:48>(v6149)
  t493 = extract<47:40>(v6149)
  t494 = extract<39:32>(v6149)
  t495 = extract<31:24>(v6149)
  t496 = extract<23:16>(v6149)
  t497 = extract<15:8>(v6149)
  t498 = extract<63:56>(v6214)
  t499 = extract<55:48>(v6214)
  t500 = extract<47:40>(v6214)
  t501 = extract<39:32>(v6214)
  t502 = extract<31:24>(v6214)
  t503 = extract<23:16>(v6214)
  t504 = extract<15:8>(v6214)
  t505 = extract<7:0>(v6443)
  t506 = (0x2 * extract<7:0>(v6443))
  t507 = (0x3 * extract<7:0>(v6443))
  t508 = (0x4 * extract<7:0>(v6443))
  t509 = (0x5 * extract<7:0>(v6443))
  t510 = (0x6 * extract<7:0>(v6443))
  t511 = (0x7 * extract<7:0>(v6443))
  t512 = (0x8 * extract<7:0>(v6443))
  t513 = (0x9 * extract<7:0>(v6443))
  t514 = (0xa * extract<7:0>(v6443))
  t515 = (0xb * extract<7:0>(v6443))
  t516 = (0xc * extract<7:0>(v6443))
  t517 = (0xd * extract<7:0>(v6443))
  t518 = (0xe * extract<7:0>(v6443))
  t519 = (0xf * extract<7:0>(v6443))
  t520 = (0x10 * extract<7:0>(v6443))
  t521 = (0x11 * extract<7:0>(v6443))
  t522 = (0x12 * extract<7:0>(v6443))
  t523 = (0x13 * extract<7:0>(v6443))
  t524 = (0x14 * extract<7:0>(v6443))
  t525 = (0x15 * extract<7:0>(v6443))
  t526 = (0x16 * extract<7:0>(v6443))
  t527 = (0x17 * extract<7:0>(v6443))
  t528 = (0x18 * extract<7:0>(v6443))
  t529 = (0x19 * extract<7:0>(v6443))
  t530 = (0x1a * extract<7:0>(v6443))
  t531 = (0x1b * extract<7:0>(v6443))
  t532 = (0x1c * extract<7:0>(v6443))
  t533 = (0x1d * extract<7:0>(v6443))
  t534 = (0x1e * extract<7:0>(v6443))
  t535 = (0x1f * extract<7:0>(v6443))
  t536 = (0x20 * extract<7:0>(v6443))
  t537 = (0x21 * extract<7:0>(v6443))
  t538 = (0x22 * extract<7:0>(v6443))
  t539 = (0x23 * extract<7:0>(v6443))
  t540 = (0x24 * extract<7:0>(v6443))
  t541 = (0x25 * extract<7:0>(v6443))
  t542 = (0x26 * extract<7:0>(v6443))
  t543 = (0x27 * extract<7:0>(v6443))
  t544 = (0x28 * extract<7:0>(v6443))
  t545 = (0x29 * extract<7:0>(v6443))
  t546 = (0x2a * extract<7:0>(v6443))
  t547 = (0x2b * extract<7:0>(v6443))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d3eb6a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423b6263: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1423b629c: mov rdx, rcx
    rdx = v2832;

    // 0x1423b62a4: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1423b6303: sub rax, rcx
    rax = v2922;

    // 0x1423b631f: add rsi, rcx
    rsi = v2952;

    // 0x1423b6322: add rsi, rdx
    rsi = v2960;

    // 0x1423b6337: mov rsi, rdi
    rsi = v2847;

    // 0x1423b6353: mov rax, rsi
    rax = v3009;

    // 0x1423b6359: mov rdi, rax
    rdi = v3020;

    // 0x1423b636c: mov rax, rcx
    rax = v3002;

    // 0x1423b6375: add rax, rdi
    rax = v3025;

    // 0x1423b63a0: mov r8, rax
    r8 = v3054;

    // 0x1423b63a7: mov rdi, rax
    rdi = v3054;

    // 0x1423b63c9: mov rbp, r12
    rbp = v2673;

    // 0x1423b63ef: mov r15, rax
    r15 = v3054;

    // 0x1423b6437: mov rsi, qword ptr [rbp + 0xc0]
    rsi = v2390;

    // 0x1423b6447: mov r12, qword ptr [rbp + 0x100]
    r12 = v2055;

    // 0x1423b644e: mov r11, rbp
    r11 = v3205;

    // 0x1423b6482: mov rcx, rsi
    rcx = v3394;

    // 0x1423b64a6: lea rax, [rdi + rdx]
    rax = v3467;

    // 0x1423b64b7: mov r15, r10
    r15 = v2790;

    // 0x1423b64bd: sub rsi, rdx
    rsi = v3539;

    // 0x1423b64d1: add rcx, rax
    rcx = v3526;

    // 0x1423b64e6: mov rsi, r12
    rsi = v3409;

    // 0x1423b64e9: xor rsi, rdx
    rsi = t1;

    // 0x1423b64ec: imul rsi, rdx
    rsi = t2;

    // 0x1423b64f0: mov rcx, rsi
    rcx = v3599;

    // 0x1423b64f3: shr rcx, 0x3c
    rcx = t3;

    // 0x1423b64f7: mov r10, rsi
    r10 = v3599;

    // 0x1423b64fa: shr r10, 0x20
    r10 = t4;

    // 0x1423b64fe: shr r10, cl
    r10 = t5;

    // 0x1423b6501: xor r10, rsi
    r10 = t6;

    // 0x1423b650e: mov rdi, r12
    rdi = v3409;

    // 0x1423b6511: xor rdi, rsi
    rdi = t7;

    // 0x1423b6514: imul rdi, rsi
    rdi = t8;

    // 0x1423b6518: mov rcx, rdi
    rcx = v3646;

    // 0x1423b651b: shr rcx, 0x3c
    rcx = t9;

    // 0x1423b651f: mov r8, rdi
    r8 = v3646;

    // 0x1423b6522: shr r8, 0x20
    r8 = t10;

    // 0x1423b6526: shr r8, cl
    r8 = t11;

    // 0x1423b6529: imul r10, rdx
    r10 = t12;

    // 0x1423b652d: xor r8, rdi
    r8 = t13;

    // 0x1423b6530: imul r8, rsi
    r8 = t14;

    // 0x1423b6534: xor r8, r10
    r8 = t15;

    // 0x1423b6541: mov rsi, r12
    rsi = v3409;

    // 0x1423b6549: xor rsi, rdx
    rsi = t16;

    // 0x1423b654c: imul rsi, rdx
    rsi = t17;

    // 0x1423b6550: mov rcx, rsi
    rcx = v3719;

    // 0x1423b6553: shr rcx, 0x3c
    rcx = t18;

    // 0x1423b6557: mov rdi, rsi
    rdi = v3719;

    // 0x1423b655a: shr rdi, 0x20
    rdi = t19;

    // 0x1423b655e: shr rdi, cl
    rdi = t20;

    // 0x1423b656b: xor rax, r8
    rax = t21;

    // 0x1423b656e: mov r13, rax
    r13 = v3750;

    // 0x1423b6571: xor rdi, rsi
    rdi = t22;

    // 0x1423b6574: imul rdi, rdx
    rdi = t23;

    // 0x1423b6578: xor rdi, r10
    rdi = t24;

    // 0x1423b6585: xor rbp, rdi
    rbp = t25;

    // 0x1423b6592: mov rdi, r12
    rdi = v3409;

    // 0x1423b6595: xor rdi, rsi
    rdi = t26;

    // 0x1423b6598: imul rdi, rsi
    rdi = t27;

    // 0x1423b659c: mov rcx, rdi
    rcx = v3797;

    // 0x1423b659f: shr rcx, 0x3c
    rcx = t28;

    // 0x1423b65a3: mov r8, rdi
    r8 = v3797;

    // 0x1423b65a6: shr r8, 0x20
    r8 = t29;

    // 0x1423b65aa: shr r8, cl
    r8 = t30;

    // 0x1423b65ad: xor r8, rdi
    r8 = t31;

    // 0x1423b65b0: imul r8, rsi
    r8 = t32;

    // 0x1423b65b4: xor r8, r10
    r8 = t33;

    // 0x1423b65c3: xor rsi, r8
    rsi = t34;

    // 0x1423b65c6: sete al
    rax = t35;

    // 0x1423b65ce: mov rax, r11
    rax = v3411;

    // 0x1423b65d1: mov r12, qword ptr [r11 + 0x88]
    r12 = v2058;

    // 0x1423b65e2: mov r11, r12
    r11 = v3875;

    // 0x1423b65e5: xor r11, r8
    r11 = t36;

    // 0x1423b65e8: imul r11, r8
    r11 = t37;

    // 0x1423b65ec: mov rcx, r11
    rcx = v3888;

    // 0x1423b65ef: shr rcx, 0x3c
    rcx = t38;

    // 0x1423b65f3: mov rdi, r11
    rdi = v3888;

    // 0x1423b65f6: shr rdi, 0x20
    rdi = t39;

    // 0x1423b65fa: shr rdi, cl
    rdi = t40;

    // 0x1423b65fd: xor rdi, r11
    rdi = t41;

    // 0x1423b660a: mov rbx, r12
    rbx = v3875;

    // 0x1423b660d: xor rbx, r11
    rbx = t42;

    // 0x1423b6610: imul rbx, r11
    rbx = t43;

    // 0x1423b6614: mov rcx, rbx
    rcx = v3935;

    // 0x1423b6617: shr rcx, 0x3c
    rcx = t44;

    // 0x1423b661b: mov r14, rbx
    r14 = v3935;

    // 0x1423b661e: shr r14, 0x20
    r14 = t45;

    // 0x1423b6622: shr r14, cl
    r14 = t46;

    // 0x1423b6625: imul rdi, r8
    rdi = t47;

    // 0x1423b6629: xor r14, rbx
    r14 = t48;

    // 0x1423b662c: imul r14, r11
    r14 = t49;

    // 0x1423b6630: xor r14, rdi
    r14 = t50;

    // 0x1423b663d: mov r11, r12
    r11 = v3875;

    // 0x1423b6640: xor r11, r8
    r11 = t51;

    // 0x1423b6643: imul r11, r8
    r11 = t52;

    // 0x1423b6647: mov rcx, r11
    rcx = v3997;

    // 0x1423b664a: shr rcx, 0x3c
    rcx = t53;

    // 0x1423b664e: mov rbx, r11
    rbx = v3997;

    // 0x1423b6651: shr rbx, 0x20
    rbx = t54;

    // 0x1423b6655: shr rbx, cl
    rbx = t55;

    // 0x1423b6662: xor rcx, r14
    rcx = t56;

    // 0x1423b6665: xor rbx, r11
    rbx = t57;

    // 0x1423b6668: imul rbx, r8
    rbx = t58;

    // 0x1423b666c: xor rbx, rdi
    rbx = t59;

    // 0x1423b6679: xor r8, rbx
    r8 = t60;

    // 0x1423b667c: or r8, rcx
    r8 = t61;

    // 0x1423b6689: mov rbx, r12
    rbx = v3875;

    // 0x1423b668c: xor rbx, r11
    rbx = t62;

    // 0x1423b668f: imul rbx, r11
    rbx = t63;

    // 0x1423b6693: mov rcx, rbx
    rcx = v4080;

    // 0x1423b6696: shr rcx, 0x3c
    rcx = t64;

    // 0x1423b669a: mov r14, rbx
    r14 = v4080;

    // 0x1423b669d: shr r14, 0x20
    r14 = t65;

    // 0x1423b66a1: shr r14, cl
    r14 = t66;

    // 0x1423b66a4: xor r14, rbx
    r14 = t67;

    // 0x1423b66a7: imul r14, r11
    r14 = t68;

    // 0x1423b66ab: xor r14, rdi
    r14 = t69;

    // 0x1423b66b8: xor rcx, r14
    rcx = t70;

    // 0x1423b66c6: or rcx, r8
    rcx = t71;

    // 0x1423b66ce: sete cl
    rcx = t72;

    // 0x1423b66e2: mov r9, rcx
    r9 = v4167;

    // 0x1423b66e5: or r9, r8
    r9 = v4185;

    // 0x1423b6704: or rsi, r13
    rsi = t73;

    // 0x1423b6707: mov r15, r13
    r15 = v3757;

    // 0x1423b670a: or rsi, rbp
    rsi = t74;

    // 0x1423b670d: setne bl
    rbx = t75;

    // 0x1423b6710: or bl, r8b
    rbx = t76;

    // 0x1423b6713: and bl, cl
    rbx = t77;

    // 0x1423b6715: movzx ecx, bl
    rcx = t78;

    // 0x1423b6718: or rcx, r9
    rcx = v4276;

    // 0x1423b672a: imul rsi, rcx
    rsi = t79;

    // 0x1423b672e: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1423b6732: mov rdx, rax
    rdx = v3873;

    // 0x1423b6744: mov r11, rcx
    r11 = v4302;

    // 0x1423b6747: mov rbx, rcx
    rbx = v4302;

    // 0x1423b674a: xor r11, r8
    r11 = t80;

    // 0x1423b674d: imul r11, r8
    r11 = t81;

    // 0x1423b6751: mov rcx, r11
    rcx = v4330;

    // 0x1423b6754: shr rcx, 0x3c
    rcx = t82;

    // 0x1423b6758: mov r9, r11
    r9 = v4330;

    // 0x1423b675b: shr r9, 0x20
    r9 = t83;

    // 0x1423b675f: shr r9, cl
    r9 = t84;

    // 0x1423b676c: add rax, rsi
    rax = t85;

    // 0x1423b676f: xor r9, r11
    r9 = t86;

    // 0x1423b6772: imul r9, r8
    r9 = t87;

    // 0x1423b6780: mov r8, rbx
    r8 = v4321;

    // 0x1423b6783: xor r8, rsi
    r8 = t88;

    // 0x1423b6786: imul r8, rsi
    r8 = t89;

    // 0x1423b678a: mov rcx, r8
    rcx = v4391;

    // 0x1423b678d: shr rcx, 0x3c
    rcx = t90;

    // 0x1423b6791: mov r11, r8
    r11 = v4391;

    // 0x1423b6794: shr r11, 0x20
    r11 = t91;

    // 0x1423b6798: shr r11, cl
    r11 = t92;

    // 0x1423b679b: xor r11, r8
    r11 = t93;

    // 0x1423b679e: imul r11, rsi
    r11 = t94;

    // 0x1423b67a2: xor r11, r9
    r11 = t95;

    // 0x1423b67af: mov r13, rbx
    r13 = v4321;

    // 0x1423b67b2: xor rbx, r8
    rbx = t96;

    // 0x1423b67b5: imul rbx, r8
    rbx = t97;

    // 0x1423b67b9: mov rcx, rbx
    rcx = v4449;

    // 0x1423b67bc: shr rcx, 0x3c
    rcx = t98;

    // 0x1423b67c0: mov r14, rbx
    r14 = v4449;

    // 0x1423b67c3: shr r14, 0x20
    r14 = t99;

    // 0x1423b67c7: shr r14, cl
    r14 = t100;

    // 0x1423b67d4: add rsi, r11
    rsi = t101;

    // 0x1423b67d7: xor r14, rbx
    r14 = t102;

    // 0x1423b67da: imul r14, r8
    r14 = t103;

    // 0x1423b67de: xor r14, r9
    r14 = t104;

    // 0x1423b67eb: mov r11, r13
    r11 = v4440;

    // 0x1423b67f3: xor r11, r8
    r11 = t105;

    // 0x1423b67f6: imul r11, r8
    r11 = t106;

    // 0x1423b67fa: mov rcx, r11
    rcx = v4528;

    // 0x1423b67fd: shr rcx, 0x3c
    rcx = t107;

    // 0x1423b6801: mov rbx, r11
    rbx = v4528;

    // 0x1423b6804: shr rbx, 0x20
    rbx = t108;

    // 0x1423b6808: shr rbx, cl
    rbx = t109;

    // 0x1423b6815: xor rcx, r14
    rcx = t110;

    // 0x1423b6818: xor rbx, r11
    rbx = t111;

    // 0x1423b681b: imul rbx, r8
    rbx = t112;

    // 0x1423b681f: imul rax, qword ptr [rdx + 0xe8]
    rax = t113;

    // 0x1423b682f: xor rbx, r9
    rbx = t114;

    // 0x1423b683c: xor r8, rbx
    r8 = t115;

    // 0x1423b6841: or r8, rcx
    r8 = t116;

    // 0x1423b6844: sete bl
    rbx = t117;

    // 0x1423b6851: mov r11, r13
    r11 = v4440;

    // 0x1423b6854: xor r11, r8
    r11 = t118;

    // 0x1423b6857: imul r11, r8
    r11 = t119;

    // 0x1423b685b: mov rcx, r11
    rcx = v4635;

    // 0x1423b685e: shr rcx, 0x3c
    rcx = t120;

    // 0x1423b6862: mov r14, r11
    r14 = v4635;

    // 0x1423b6865: shr r14, 0x20
    r14 = t121;

    // 0x1423b6869: shr r14, cl
    r14 = t122;

    // 0x1423b686c: xor r14, r11
    r14 = t123;

    // 0x1423b686f: imul r14, r8
    r14 = t124;

    // 0x1423b6873: xor r14, r9
    r14 = t125;

    // 0x1423b6888: sete al
    rax = t126;

    // 0x1423b688b: and eax, ebx
    rax = t127;

    // 0x1423b6892: imul rsi, rax
    rsi = t128;

    // 0x1423b6896: mov r13, qword ptr [rsp + 0x20]
    r13 = v3537;

    // 0x1423b689e: mov r8, qword ptr [rsp + 0x10]
    r8 = v2832;

    // 0x1423b68b5: sub r9, rsi
    r9 = t129;

    // 0x1423b68bc: or rbp, r15
    rbp = t130;

    // 0x1423b68bf: sete cl
    rcx = t131;

    // 0x1423b68d3: mov rax, qword ptr [rsp + 0x18]
    rax = v3409;

    // 0x1423b68d8: xor rax, r8
    rax = t132;

    // 0x1423b68db: imul rax, r8
    rax = t133;

    // 0x1423b68df: mov rcx, rax
    rcx = v4786;

    // 0x1423b68e2: shr rcx, 0x3c
    rcx = t134;

    // 0x1423b68e6: mov r11, rax
    r11 = v4786;

    // 0x1423b68e9: shr r11, 0x20
    r11 = t135;

    // 0x1423b68ed: shr r11, cl
    r11 = t136;

    // 0x1423b68f0: mov r14, qword ptr [rsp + 0x38]
    r14 = v3860;

    // 0x1423b68f8: xor r11, rax
    r11 = t137;

    // 0x1423b68fb: imul r11, r8
    r11 = t138;

    // 0x1423b68ff: xor r11, r10
    r11 = t139;

    // 0x1423b6907: add r9, rsi
    r9 = v4715;

    // 0x1423b690a: sub r11, r9
    r11 = t140;

    // 0x1423b6917: mov rsi, r12
    rsi = v3875;

    // 0x1423b691a: xor rsi, rdx
    rsi = t141;

    // 0x1423b691d: imul rsi, rdx
    rsi = t142;

    // 0x1423b6921: mov rcx, rsi
    rcx = v4880;

    // 0x1423b6924: shr rcx, 0x3c
    rcx = t143;

    // 0x1423b6928: mov r10, rsi
    r10 = v4880;

    // 0x1423b692b: shr r10, 0x20
    r10 = t144;

    // 0x1423b692f: shr r10, cl
    r10 = t145;

    // 0x1423b693c: add rcx, r11
    rcx = t146;

    // 0x1423b694d: sub r8, r9
    r8 = t147;

    // 0x1423b6950: sub r8, rcx
    r8 = v4925;

    // 0x1423b6953: xor r10, rsi
    r10 = t148;

    // 0x1423b6956: imul r10, rdx
    r10 = t149;

    // 0x1423b695a: xor r10, rdi
    r10 = t150;

    // 0x1423b6965: mov rbx, qword ptr [rsp + 0x58]
    rbx = v4185;

    // 0x1423b696e: mov rax, r10
    rax = v4952;

    // 0x1423b6971: sub rax, r9
    rax = t151;

    // 0x1423b6974: sub rax, rcx
    rax = v4978;

    // 0x1423b6977: sub rax, r8
    rax = v4986;

    // 0x1423b6984: add rdx, rax
    rdx = t152;

    // 0x1423b6987: mov rsi, qword ptr [rsp + 0x40]
    rsi = v3873;

    // 0x1423b698c: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x1423b6997: add r9, rax
    r9 = t153;

    // 0x1423b699a: add r9, rcx
    r9 = v5027;

    // 0x1423b699d: add r9, r8
    r9 = v5035;

    // 0x1423b69aa: add rax, r9
    rax = t154;

    // 0x1423b69ad: mov r15, qword ptr [rsp + 0x60]
    r15 = v4167;

    // 0x1423b69b6: add rax, rdx
    rax = v5053;

    // 0x1423b69dd: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x1423b69e1: mov r13, rsi
    r13 = v5012;

    // 0x1423b69ee: imul r10, rax
    r10 = t155;

    // 0x1423b69f2: lea rsi, [rcx + rax]
    rsi = t156;

    // 0x1423b69f6: mov rbp, qword ptr [rsp + 0x48]
    rbp = v4697;

    // 0x1423b69fb: mov r9, rbp
    r9 = v5125;

    // 0x1423b69fe: imul r9, rsi
    r9 = t157;

    // 0x1423b6a0c: imul rax, r12
    rax = t158;

    // 0x1423b6a10: lea r11, [rcx + rax]
    r11 = t159;

    // 0x1423b6a14: sub r11, r9
    r11 = t160;

    // 0x1423b6a17: add r10, rcx
    r10 = t161;

    // 0x1423b6a1a: sub r10, r9
    r10 = t162;

    // 0x1423b6a24: sub rcx, r9
    rcx = t163;

    // 0x1423b6a27: sub rsi, r9
    rsi = t164;

    // 0x1423b6a2a: add r9, rdx
    r9 = t165;

    // 0x1423b6a2d: mov r8, qword ptr [rsp + 0x50]
    r8 = v4725;

    // 0x1423b6a36: sub r10, r11
    r10 = v5157;

    // 0x1423b6a39: sub rcx, r11
    rcx = v5175;

    // 0x1423b6a3c: sub rsi, r11
    rsi = v5183;

    // 0x1423b6a3f: add r9, r11
    r9 = v5191;

    // 0x1423b6a46: sub rcx, r10
    rcx = v5213;

    // 0x1423b6a49: sub rsi, r10
    rsi = v5221;

    // 0x1423b6a4c: add r9, r10
    r9 = v5229;

    // 0x1423b6a53: sub rsi, rcx
    rsi = v5249;

    // 0x1423b6a56: add r9, rcx
    r9 = v5257;

    // 0x1423b6a63: add rcx, r9
    rcx = t166;

    // 0x1423b6a66: mov r9, r15
    r9 = v5061;

    // 0x1423b6a6d: add rcx, rsi
    rcx = v5287;

    // 0x1423b6a7f: mov rdx, qword ptr [rsp + 0x28]
    rdx = v4278;

    // 0x1423b6a84: imul rcx, rdx
    rcx = t167;

    // 0x1423b6a92: add rsi, rcx
    rsi = t168;

    // 0x1423b6a95: imul rsi, rdi
    rsi = t169;

    // 0x1423b6aa8: imul rcx, r12
    rcx = t170;

    // 0x1423b6aac: imul rcx, rdx
    rcx = t171;

    // 0x1423b6ab0: add rcx, rax
    rcx = t172;

    // 0x1423b6ac2: mov rcx, qword ptr [rsp + 0xb0]
    rcx = v2847;

    // 0x1423b6ace: mov r15, rcx
    r15 = v5384;

    // 0x1423b6ad1: mov rsi, rcx
    rsi = v5384;

    // 0x1423b6ad4: mov rdi, qword ptr [rsp + 0xa0]
    rdi = v3467;

    // 0x1423b6adf: mov rcx, r15
    rcx = v5396;

    // 0x1423b6ae2: mov r10, rbp
    r10 = v5125;

    // 0x1423b6ae5: imul rcx, rbp
    rcx = t173;

    // 0x1423b6ae9: mov rdx, r14
    rdx = v4817;

    // 0x1423b6aec: mov r11, r14
    r11 = v4817;

    // 0x1423b6af4: mov r14, r8
    r14 = v5199;

    // 0x1423b6af7: or rdx, r8
    rdx = v5199;

    // 0x1423b6afd: sub rax, rcx
    rax = t174;

    // 0x1423b6b04: lea rdx, [rcx + rdi]
    rdx = t175;

    // 0x1423b6b08: sub r15, rcx
    r15 = t176;

    // 0x1423b6b0b: add rdx, rax
    rdx = v5456;

    // 0x1423b6b0e: sub r15, rax
    r15 = v5458;

    // 0x1423b6b1a: add r15, rdx
    r15 = v5466;

    // 0x1423b6b27: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2057;

    // 0x1423b6b2e: sub rcx, rax
    rcx = v5505;

    // 0x1423b6b37: or rdi, r9
    rdi = v5517;

    // 0x1423b6b3a: imul rdi, rcx
    rdi = v5507;

    // 0x1423b6b3e: add rdi, rax
    rdi = v5531;

    // 0x1423b6b41: mov r13, qword ptr [r13 + 0x170]
    r13 = v2049;

    // 0x1423b6b52: imul r8, r13
    r8 = t177;

    // 0x1423b6b56: mov rcx, qword ptr [rsp + 8]
    rcx = v4440;

    // 0x1423b6b5b: sub r13, rcx
    r13 = t178;

    // 0x1423b6b5e: imul r10, r13
    r10 = t179;

    // 0x1423b6b67: add rcx, r10
    rcx = t180;

    // 0x1423b6b6a: mov rax, qword ptr [rsp + 0x18]
    rax = v3409;

    // 0x1423b6b6f: sub rax, rcx
    rax = t181;

    // 0x1423b6b7b: add rcx, rax
    rcx = v5576;

    // 0x1423b6b83: sub r8, rcx
    r8 = t182;

    // 0x1423b6b8f: mov edx, r12d
    rdx = t183;

    // 0x1423b6b92: and edx, ebx
    rdx = t184;

    // 0x1423b6b99: mov ecx, r12d
    rcx = t185;

    // 0x1423b6b9c: and ecx, eax
    rcx = t186;

    // 0x1423b6b9e: add ecx, ecx
    rcx = t187;

    // 0x1423b6ba0: add eax, r12d
    rax = t188;

    // 0x1423b6ba3: and eax, ebx
    rax = t189;

    // 0x1423b6ba5: neg ecx
    rcx = t190;

    // 0x1423b6ba7: lea esi, [r12 + rcx]
    rsi = t191;

    // 0x1423b6bab: add esi, 0x3538ff11
    rsi = t192;

    // 0x1423b6bb1: and esi, ebx
    rsi = t193;

    // 0x1423b6bb3: mov r14, r12
    r14 = v3875;

    // 0x1423b6bb6: shr r14, 0x1f
    r14 = t194;

    // 0x1423b6bba: mov r10d, r14d
    r10 = t195;

    // 0x1423b6bbd: and r10d, ebx
    r10 = t196;

    // 0x1423b6bc0: mov r11, r12
    r11 = v3875;

    // 0x1423b6bc3: shr r11, 0x1e
    r11 = t197;

    // 0x1423b6bc7: and r11d, 0x4751d7c
    r11 = t198;

    // 0x1423b6bd2: seta cl
    rcx = t199;

    // 0x1423b6bd7: adc r14d, 0x23a8ebe
    r14 = t200;

    // 0x1423b6bde: mov eax, r14d
    rax = t200;

    // 0x1423b6be1: sub eax, r11d
    rax = t201;

    // 0x1423b6be4: sub eax, ecx
    rax = t202;

    // 0x1423b6be6: mov edx, eax
    rdx = t202;

    // 0x1423b6be8: shl rax, 0x1f
    rax = t203;

    // 0x1423b6bec: or rsi, rax
    rsi = t204;

    // 0x1423b6bef: and edx, ebx
    rdx = t205;

    // 0x1423b6bf1: and r14d, ebx
    r14 = t206;

    // 0x1423b6bf4: mov r9, r12
    r9 = v3875;

    // 0x1423b6bf7: mov rbx, r12
    rbx = v3875;

    // 0x1423b6bfa: shr rbx, 0x3e
    rbx = t207;

    // 0x1423b6bfe: shr r9, 0x3d
    r9 = t208;

    // 0x1423b6c02: and r9b, 2
    r9 = t209;

    // 0x1423b6c09: seta al
    rax = t210;

    // 0x1423b6c16: mov rbp, qword ptr [rsp + 0xb8]
    rbp = v2968;

    // 0x1423b6c1e: mov r12, qword ptr [rsp + 0xa8]
    r12 = v3569;

    // 0x1423b6c2a: or r11d, ecx
    r11 = t211;

    // 0x1423b6c2d: sete dl
    rdx = t212;

    // 0x1423b6c30: and cl, dl
    rcx = t213;

    // 0x1423b6c32: or cl, al
    rcx = t214;

    // 0x1423b6c34: or cl, r9b
    rcx = t215;

    // 0x1423b6c3a: mov r12, qword ptr [rsp + 0x40]
    r12 = v3873;

    // 0x1423b6c3f: mov r11, qword ptr [rsp + 0x78]
    r11 = v5067;

    // 0x1423b6c48: mov rax, qword ptr [rsp + 0x20]
    rax = v5301;

    // 0x1423b6c52: mov rax, qword ptr [rsp + 0x70]
    rax = v5338;

    // 0x1423b6c5c: mov rax, qword ptr [rsp + 0x28]
    rax = v5363;

    // 0x1423b6c69: mov rax, qword ptr [rsp + 0x98]
    rax = v4577;

    // 0x1423b6c89: adc bl, 0
    rbx = t216;

    // 0x1423b6c8c: sub bl, cl
    rbx = t217;

    // 0x1423b6c98: and rax, rsi
    rax = t218;

    // 0x1423b6c9b: inc bl
    rbx = t219;

    // 0x1423b6c9d: movzx ecx, bl
    rcx = t220;

    // 0x1423b6ca0: shl rcx, 0x3e
    rcx = t221;

    // 0x1423b6ca4: mov rdx, qword ptr [rsp + 8]
    rdx = v5609;

    // 0x1423b6ca9: sub rax, rdx
    rax = t222;

    // 0x1423b6cac: add rax, rcx
    rax = t223;

    // 0x1423b6caf: mov rcx, qword ptr [rsp + 0x18]
    rcx = v5594;

    // 0x1423b6cb4: add rcx, qword ptr [rsp + 0x30]
    rcx = v5561;

    // 0x1423b6cb9: sub r13, rcx
    r13 = t224;

    // 0x1423b6cbc: lea rcx, [rdx + r8]
    rcx = v6067;

    // 0x1423b6cc0: sub rax, r8
    rax = v6077;

    // 0x1423b6cc3: sub r13, r8
    r13 = v6095;

    // 0x1423b6cc6: mov r8, qword ptr [rsp + 0x58]
    r8 = v4185;

    // 0x1423b6ccf: add rcx, rax
    rcx = v6103;

    // 0x1423b6cd2: sub r13, rax
    r13 = v6113;

    // 0x1423b6cd5: mov r10, qword ptr [rsp + 0x60]
    r10 = v4167;

    // 0x1423b6cde: add r13, rcx
    r13 = v6127;

    // 0x1423b6ce9: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4835;

    // 0x1423b6cee: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4952;

    // 0x1423b6cf6: sub rdx, rcx
    rdx = t225;

    // 0x1423b6d03: add rax, rdx
    rax = t226;

    // 0x1423b6d06: add rcx, qword ptr [rsp + 0x80]
    rcx = t227;

    // 0x1423b6d0e: mov rdx, rcx
    rdx = v6190;

    // 0x1423b6d1b: add rcx, rdx
    rcx = t228;

    // 0x1423b6d22: add rcx, rax
    rcx = v6202;

    // 0x1423b6d37: mov rdx, qword ptr [rsp + 0x48]
    rdx = v4697;

    // 0x1423b6d3c: imul rax, rdx
    rax = t229;

    // 0x1423b6d4a: imul rcx, rdx
    rcx = t230;

    // 0x1423b6d58: add rdx, rcx
    rdx = t231;

    // 0x1423b6d61: sub rcx, rdx
    rcx = v6243;

    // 0x1423b6d6e: add rsi, rcx
    rsi = t232;

    // 0x1423b6d77: sub rcx, rsi
    rcx = v6261;

    // 0x1423b6d84: add rdi, rcx
    rdi = t233;

    // 0x1423b6d8b: sub rcx, rdi
    rcx = v6283;

    // 0x1423b6d98: add r8, rcx
    r8 = t234;

    // 0x1423b6d9f: add rax, qword ptr [rsp + 0x68]
    rax = t235;

    // 0x1423b6da4: add rax, rdx
    rax = v6327;

    // 0x1423b6da7: add rax, rsi
    rax = v6335;

    // 0x1423b6daa: add rax, rdi
    rax = v6343;

    // 0x1423b6dad: add rax, r8
    rax = v6351;

    // 0x1423b6dba: add rcx, rax
    rcx = t236;

    // 0x1423b6dbd: add rcx, r11
    rcx = t237;

    // 0x1423b6dc7: pop rbp
    rbp = v2057;

    // 0x14044cb1b: mov rsp, r12
    rsp = v5935;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5950;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5963;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5976;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5989;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5486;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5535;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v6149;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044cb2b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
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
    *(uint8_t*)0x7fff001fee77 = t245;
    *(uint8_t*)0x7fff001fee76 = t246;
    *(uint8_t*)0x7fff001fee75 = t247;
    *(uint8_t*)0x7fff001fee74 = t248;
    *(uint8_t*)0x7fff001fee73 = t249;
    *(uint8_t*)0x7fff001fee72 = t250;
    *(uint8_t*)0x7fff001fee71 = t251;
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
    *(uint8_t*)0x7fff001fee97 = t252;
    *(uint8_t*)0x7fff001fee96 = t253;
    *(uint8_t*)0x7fff001fee95 = t254;
    *(uint8_t*)0x7fff001fee94 = t255;
    *(uint8_t*)0x7fff001fee93 = t256;
    *(uint8_t*)0x7fff001fee92 = t257;
    *(uint8_t*)0x7fff001fee91 = t258;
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
    *(uint8_t*)0x7fff001feecf = t259;
    *(uint8_t*)0x7fff001feece = t260;
    *(uint8_t*)0x7fff001feecd = t261;
    *(uint8_t*)0x7fff001feecc = t262;
    *(uint8_t*)0x7fff001feecb = t263;
    *(uint8_t*)0x7fff001feeca = t264;
    *(uint8_t*)0x7fff001feec9 = t265;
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
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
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
    *(uint8_t*)0x7fff001fef2f = t273;
    *(uint8_t*)0x7fff001fef2e = t274;
    *(uint8_t*)0x7fff001fef2d = t275;
    *(uint8_t*)0x7fff001fef2c = t276;
    *(uint8_t*)0x7fff001fef2b = t277;
    *(uint8_t*)0x7fff001fef2a = t278;
    *(uint8_t*)0x7fff001fef29 = t279;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t280;
    *(uint8_t*)0x7fff001fef3e = t281;
    *(uint8_t*)0x7fff001fef3d = t282;
    *(uint8_t*)0x7fff001fef3c = t283;
    *(uint8_t*)0x7fff001fef3b = t284;
    *(uint8_t*)0x7fff001fef3a = t285;
    *(uint8_t*)0x7fff001fef39 = t286;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t287;
    *(uint8_t*)0x7fff001fef46 = t288;
    *(uint8_t*)0x7fff001fef45 = t289;
    *(uint8_t*)0x7fff001fef44 = t290;
    *(uint8_t*)0x7fff001fef43 = t291;
    *(uint8_t*)0x7fff001fef42 = t292;
    *(uint8_t*)0x7fff001fef41 = t293;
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
    *(uint8_t*)0x7fff001fef67 = t294;
    *(uint8_t*)0x7fff001fef66 = t295;
    *(uint8_t*)0x7fff001fef65 = t296;
    *(uint8_t*)0x7fff001fef64 = t297;
    *(uint8_t*)0x7fff001fef63 = t298;
    *(uint8_t*)0x7fff001fef62 = t299;
    *(uint8_t*)0x7fff001fef61 = t300;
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
    *(uint8_t*)0x7fff001fef97 = t301;
    *(uint8_t*)0x7fff001fef96 = t302;
    *(uint8_t*)0x7fff001fef95 = t303;
    *(uint8_t*)0x7fff001fef94 = t304;
    *(uint8_t*)0x7fff001fef93 = t305;
    *(uint8_t*)0x7fff001fef92 = t306;
    *(uint8_t*)0x7fff001fef91 = t307;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t308;
    *(uint8_t*)0x7fff001fef9e = t309;
    *(uint8_t*)0x7fff001fef9d = t310;
    *(uint8_t*)0x7fff001fef9c = t311;
    *(uint8_t*)0x7fff001fef9b = t312;
    *(uint8_t*)0x7fff001fef9a = t313;
    *(uint8_t*)0x7fff001fef99 = t314;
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
    *(uint8_t*)0x7fff001fefb7 = t315;
    *(uint8_t*)0x7fff001fefb6 = t316;
    *(uint8_t*)0x7fff001fefb5 = t317;
    *(uint8_t*)0x7fff001fefb4 = t318;
    *(uint8_t*)0x7fff001fefb3 = t319;
    *(uint8_t*)0x7fff001fefb2 = t320;
    *(uint8_t*)0x7fff001fefb1 = t321;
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

    // 0x1403d1676: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d3eb7b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d3eb8c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423b625b: push rbp
    *(uint8_t*)0x7fff001fee37 = t294;
    *(uint8_t*)0x7fff001fee36 = t295;
    *(uint8_t*)0x7fff001fee35 = t296;
    *(uint8_t*)0x7fff001fee34 = t297;
    *(uint8_t*)0x7fff001fee33 = t298;
    *(uint8_t*)0x7fff001fee32 = t299;
    *(uint8_t*)0x7fff001fee31 = t300;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423b6282: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2e8e06b0fe3ac43f;

    // 0x1423b6296: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2e8e06b0fe3ac440;

    // 0x1423b629f: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fed80 = v2832;

    // 0x1423b62d7: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2595e2a0f4887d37;

    // 0x1423b62ec: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2595e2a0f4887d38;

    // 0x1423b6325: mov qword ptr [rsp + 0xb8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x14;
    *(uint8_t*)0x7fff001fee2e = 0xe1;
    *(uint8_t*)0x7fff001fee2d = 0x28;
    *(uint8_t*)0x7fff001fee2c = 0xe0;
    *(uint8_t*)0x7fff001fee2b = 0xc5;
    *(uint8_t*)0x7fff001fee2a = 0x4;
    *(uint8_t*)0x7fff001fee29 = 0xae;
    *(uint64_t*)0x7fff001fee28 = v2968;

    // 0x1423b633a: mov qword ptr [rsp + 0xb0], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v2847;

    // 0x1423b63b7: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b63c0: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b6405: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b640e: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b6425: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b6434: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b643e: mov qword ptr [rsp + 0x68], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3394;

    // 0x1423b6488: mov qword ptr [rsp + 0xa0], rdi
    *(uint8_t*)0x7fff001fee17 = 0x46;
    *(uint8_t*)0x7fff001fee16 = 0x50;
    *(uint8_t*)0x7fff001fee15 = 0x54;
    *(uint8_t*)0x7fff001fee14 = 0x5b;
    *(uint8_t*)0x7fff001fee13 = 0x62;
    *(uint8_t*)0x7fff001fee12 = 0x92;
    *(uint8_t*)0x7fff001fee11 = 0x1b;
    *(uint64_t*)0x7fff001fee10 = v3467;

    // 0x1423b64d4: mov qword ptr [rsp + 0xa8], rcx
    *(uint8_t*)0x7fff001fee1f = 0x46;
    *(uint8_t*)0x7fff001fee1e = 0x50;
    *(uint8_t*)0x7fff001fee1d = 0x54;
    *(uint8_t*)0x7fff001fee1c = 0x5b;
    *(uint8_t*)0x7fff001fee1b = 0x62;
    *(uint8_t*)0x7fff001fee1a = 0x92;
    *(uint8_t*)0x7fff001fee19 = 0x1b;
    *(uint64_t*)0x7fff001fee18 = v3569;

    // 0x1423b6544: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fed8f = t322;
    *(uint8_t*)0x7fff001fed8e = t323;
    *(uint8_t*)0x7fff001fed8d = t324;
    *(uint8_t*)0x7fff001fed8c = t325;
    *(uint8_t*)0x7fff001fed8b = t326;
    *(uint8_t*)0x7fff001fed8a = t327;
    *(uint8_t*)0x7fff001fed89 = t328;
    *(uint64_t*)0x7fff001fed88 = v3409;

    // 0x1423b65c9: mov qword ptr [rsp + 0x38], rax
    *(uint64_t*)0x7fff001feda8 = v3860;

    // 0x1423b66be: mov qword ptr [rsp + 0x20], r15
    *(uint64_t*)0x7fff001fed90 = v3537;

    // 0x1423b66d4: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4167;

    // 0x1423b66dd: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4185;

    // 0x1423b66e8: mov qword ptr [rsp + 0x90], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4200;

    // 0x1423b66f6: mov byte ptr [rsp + 7], dl
    *(uint8_t*)0x7fff001fed77 = 0xce;

    // 0x1423b6715: movzx ecx, bl
    *(bytes<0>*)<sym> = t329;
    *(bytes<0>*)<sym> = t330;

    // 0x1423b671b: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fed9f = t331;
    *(uint8_t*)0x7fff001fed9e = t332;
    *(uint8_t*)0x7fff001fed9d = t333;
    *(uint8_t*)0x7fff001fed9c = t334;
    *(uint8_t*)0x7fff001fed9b = t335;
    *(uint8_t*)0x7fff001fed9a = t336;
    *(uint8_t*)0x7fff001fed99 = t337;
    *(uint64_t*)0x7fff001fed98 = v4278;

    // 0x1423b6735: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v3873;

    // 0x1423b67ee: mov qword ptr [rsp + 8], r13
    *(uint8_t*)0x7fff001fed7f = t338;
    *(uint8_t*)0x7fff001fed7e = t339;
    *(uint8_t*)0x7fff001fed7d = t340;
    *(uint8_t*)0x7fff001fed7c = t341;
    *(uint8_t*)0x7fff001fed7b = t342;
    *(uint8_t*)0x7fff001fed7a = t343;
    *(uint8_t*)0x7fff001fed79 = t344;
    *(uint64_t*)0x7fff001fed78 = v4440;

    // 0x1423b6827: mov qword ptr [rsp + 0x98], rax
    *(uint8_t*)0x7fff001fee0f = t345;
    *(uint8_t*)0x7fff001fee0e = t346;
    *(uint8_t*)0x7fff001fee0d = t347;
    *(uint8_t*)0x7fff001fee0c = t348;
    *(uint8_t*)0x7fff001fee0b = t349;
    *(uint8_t*)0x7fff001fee0a = t350;
    *(uint8_t*)0x7fff001fee09 = t351;
    *(uint64_t*)0x7fff001fee08 = v4577;

    // 0x1423b6880: cmp r14, rcx
    *(bytes<0>*)<sym> = t352;

    // 0x1423b688b: and eax, ebx
    *(bytes<0>*)<sym> = t353;

    // 0x1423b688d: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fedbf = t354;
    *(uint8_t*)0x7fff001fedbe = t355;
    *(uint8_t*)0x7fff001fedbd = t356;
    *(uint8_t*)0x7fff001fedbc = t357;
    *(uint8_t*)0x7fff001fedbb = t358;
    *(uint8_t*)0x7fff001fedba = t359;
    *(uint8_t*)0x7fff001fedb9 = t360;
    *(uint64_t*)0x7fff001fedb8 = v4697;

    // 0x1423b68a6: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4725;

    // 0x1423b6902: mov qword ptr [rsp + 0x10], r11
    *(uint8_t*)0x7fff001fed87 = t361;
    *(uint8_t*)0x7fff001fed86 = t362;
    *(uint8_t*)0x7fff001fed85 = t363;
    *(uint8_t*)0x7fff001fed84 = t364;
    *(uint8_t*)0x7fff001fed83 = t365;
    *(uint8_t*)0x7fff001fed82 = t366;
    *(uint8_t*)0x7fff001fed81 = t367;
    *(uint64_t*)0x7fff001fed80 = v4835;

    // 0x1423b695d: mov qword ptr [rsp + 0x88], r10
    *(uint8_t*)0x7fff001fedff = t368;
    *(uint8_t*)0x7fff001fedfe = t369;
    *(uint8_t*)0x7fff001fedfd = t370;
    *(uint8_t*)0x7fff001fedfc = t371;
    *(uint8_t*)0x7fff001fedfb = t372;
    *(uint8_t*)0x7fff001fedfa = t373;
    *(uint8_t*)0x7fff001fedf9 = t374;
    *(uint64_t*)0x7fff001fedf8 = v4952;

    // 0x1423b698f: mov qword ptr [rsp + 0x80], rax
    *(uint8_t*)0x7fff001fedf7 = 0x41;
    *(uint8_t*)0x7fff001fedf6 = 0xd2;
    *(uint8_t*)0x7fff001fedf5 = 0xb0;
    *(uint8_t*)0x7fff001fedf4 = 0x19;
    *(uint8_t*)0x7fff001fedf3 = 0x3;
    *(uint8_t*)0x7fff001fedf2 = 0xa;
    *(uint8_t*)0x7fff001fedf1 = 0x8c;
    *(uint64_t*)0x7fff001fedf0 = v5014;

    // 0x1423b69b9: mov qword ptr [rsp + 0x78], rax
    *(uint8_t*)0x7fff001fedef = t375;
    *(uint8_t*)0x7fff001fedee = t376;
    *(uint8_t*)0x7fff001feded = t377;
    *(uint8_t*)0x7fff001fedec = t378;
    *(uint8_t*)0x7fff001fedeb = t379;
    *(uint8_t*)0x7fff001fedea = t380;
    *(uint8_t*)0x7fff001fede9 = t381;
    *(uint64_t*)0x7fff001fede8 = v5067;

    // 0x1423b6a70: mov qword ptr [rsp + 0x20], rcx
    *(uint8_t*)0x7fff001fed97 = t382;
    *(uint8_t*)0x7fff001fed96 = t383;
    *(uint8_t*)0x7fff001fed95 = t384;
    *(uint8_t*)0x7fff001fed94 = t385;
    *(uint8_t*)0x7fff001fed93 = t386;
    *(uint8_t*)0x7fff001fed92 = t387;
    *(uint8_t*)0x7fff001fed91 = t388;
    *(uint64_t*)0x7fff001fed90 = v5301;

    // 0x1423b6a99: mov qword ptr [rsp + 0x70], rsi
    *(uint8_t*)0x7fff001fede7 = t389;
    *(uint8_t*)0x7fff001fede6 = t390;
    *(uint8_t*)0x7fff001fede5 = t391;
    *(uint8_t*)0x7fff001fede4 = t392;
    *(uint8_t*)0x7fff001fede3 = t393;
    *(uint8_t*)0x7fff001fede2 = t394;
    *(uint8_t*)0x7fff001fede1 = t395;
    *(uint64_t*)0x7fff001fede0 = v5338;

    // 0x1423b6ab3: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fed9f = t396;
    *(uint8_t*)0x7fff001fed9e = t397;
    *(uint8_t*)0x7fff001fed9d = t398;
    *(uint8_t*)0x7fff001fed9c = t399;
    *(uint8_t*)0x7fff001fed9b = t400;
    *(uint8_t*)0x7fff001fed9a = t401;
    *(uint8_t*)0x7fff001fed99 = t402;
    *(uint64_t*)0x7fff001fed98 = v5363;

    // 0x1423b6aef: mov qword ptr [rsp + 0x38], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4817;

    // 0x1423b6b62: mov qword ptr [rsp + 0x30], r10
    *(uint8_t*)0x7fff001feda7 = t403;
    *(uint8_t*)0x7fff001feda6 = t404;
    *(uint8_t*)0x7fff001feda5 = t405;
    *(uint8_t*)0x7fff001feda4 = t406;
    *(uint8_t*)0x7fff001feda3 = t407;
    *(uint8_t*)0x7fff001feda2 = t408;
    *(uint8_t*)0x7fff001feda1 = t409;
    *(uint64_t*)0x7fff001feda0 = v5561;

    // 0x1423b6b76: mov qword ptr [rsp + 0x18], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5594;

    // 0x1423b6b7e: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed7f = t410;
    *(uint8_t*)0x7fff001fed7e = t411;
    *(uint8_t*)0x7fff001fed7d = t412;
    *(uint8_t*)0x7fff001fed7c = t413;
    *(uint8_t*)0x7fff001fed7b = t414;
    *(uint8_t*)0x7fff001fed7a = t415;
    *(uint8_t*)0x7fff001fed79 = t416;
    *(uint64_t*)0x7fff001fed78 = v5609;

    // 0x1423b6b8f: mov edx, r12d
    *(bytes<0>*)<sym> = t417;

    // 0x1423b6b92: and edx, ebx
    *(bytes<0>*)<sym> = t418;

    // 0x1423b6b99: mov ecx, r12d
    *(bytes<0>*)<sym> = t417;

    // 0x1423b6b9c: and ecx, eax
    *(bytes<0>*)<sym> = t419;

    // 0x1423b6b9e: add ecx, ecx
    *(bytes<0>*)<sym> = t420;

    // 0x1423b6ba0: add eax, r12d
    *(bytes<0>*)<sym> = t421;

    // 0x1423b6ba3: and eax, ebx
    *(bytes<0>*)<sym> = t422;

    // 0x1423b6ba5: neg ecx
    *(bytes<0>*)<sym> = t423;

    // 0x1423b6ba7: lea esi, [r12 + rcx]
    *(bytes<0>*)<sym> = t424;

    // 0x1423b6bab: add esi, 0x3538ff11
    *(bytes<0>*)<sym> = t425;

    // 0x1423b6bb1: and esi, ebx
    *(bytes<0>*)<sym> = t426;

    // 0x1423b6bba: mov r10d, r14d
    *(bytes<0>*)<sym> = t427;

    // 0x1423b6bbd: and r10d, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x1423b6bc7: and r11d, 0x4751d7c
    *(bytes<0>*)<sym> = t429;

    // 0x1423b6bd0: cmp esi, eax
    *(bytes<0>*)<sym> = t430;

    // 0x1423b6bd5: cmp eax, edx
    *(bytes<0>*)<sym> = t431;

    // 0x1423b6bd7: adc r14d, 0x23a8ebe
    *(bytes<0>*)<sym> = t432;

    // 0x1423b6be1: sub eax, r11d
    *(bytes<0>*)<sym> = t433;

    // 0x1423b6be4: sub eax, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x1423b6bef: and edx, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x1423b6bf1: and r14d, ebx
    *(bytes<0>*)<sym> = t436;

    // 0x1423b6c06: cmp edx, r14d
    *(bytes<0>*)<sym> = t437;

    // 0x1423b6c26: mov qword ptr [rdx + rbp], r12
    *(uint8_t*)0x7fff001ff00f = 0x46;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x54;
    *(uint8_t*)0x7fff001ff00c = 0x5b;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x92;
    *(uint8_t*)0x7fff001ff009 = 0x1b;
    *(uint64_t*)0x7fff001ff008 = v5883;

    // 0x1423b6c2a: or r11d, ecx
    *(bytes<0>*)<sym> = t438;

    // 0x1423b6c37: cmp r14d, r10d
    *(bytes<0>*)<sym> = t439;

    // 0x1423b6c44: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t440;
    *(uint8_t*)0x7fff001fee46 = t441;
    *(uint8_t*)0x7fff001fee45 = t442;
    *(uint8_t*)0x7fff001fee44 = t443;
    *(uint8_t*)0x7fff001fee43 = t444;
    *(uint8_t*)0x7fff001fee42 = t445;
    *(uint8_t*)0x7fff001fee41 = t446;
    *(uint64_t*)0x7fff001fee40 = v5937;

    // 0x1423b6c4d: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t447;
    *(uint8_t*)0x7fff001fee4e = t448;
    *(uint8_t*)0x7fff001fee4d = t449;
    *(uint8_t*)0x7fff001fee4c = t450;
    *(uint8_t*)0x7fff001fee4b = t451;
    *(uint8_t*)0x7fff001fee4a = t452;
    *(uint8_t*)0x7fff001fee49 = t453;
    *(uint64_t*)0x7fff001fee48 = v5950;

    // 0x1423b6c57: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t454;
    *(uint8_t*)0x7fff001fee8e = t455;
    *(uint8_t*)0x7fff001fee8d = t456;
    *(uint8_t*)0x7fff001fee8c = t457;
    *(uint8_t*)0x7fff001fee8b = t458;
    *(uint8_t*)0x7fff001fee8a = t459;
    *(uint8_t*)0x7fff001fee89 = t460;
    *(uint64_t*)0x7fff001fee88 = v5963;

    // 0x1423b6c61: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t461;
    *(uint8_t*)0x7fff001feece = t462;
    *(uint8_t*)0x7fff001feecd = t463;
    *(uint8_t*)0x7fff001feecc = t464;
    *(uint8_t*)0x7fff001feecb = t465;
    *(uint8_t*)0x7fff001feeca = t466;
    *(uint8_t*)0x7fff001feec9 = t467;
    *(uint64_t*)0x7fff001feec8 = v5976;

    // 0x1423b6c71: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t468;
    *(uint8_t*)0x7fff001fef2e = t469;
    *(uint8_t*)0x7fff001fef2d = t470;
    *(uint8_t*)0x7fff001fef2c = t471;
    *(uint8_t*)0x7fff001fef2b = t472;
    *(uint8_t*)0x7fff001fef2a = t473;
    *(uint8_t*)0x7fff001fef29 = t474;
    *(uint64_t*)0x7fff001fef28 = v5989;

    // 0x1423b6c79: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t475;
    *(uint8_t*)0x7fff001fef36 = t476;
    *(uint8_t*)0x7fff001fef35 = t477;
    *(uint8_t*)0x7fff001fef34 = t478;
    *(uint8_t*)0x7fff001fef33 = t479;
    *(uint8_t*)0x7fff001fef32 = t480;
    *(uint8_t*)0x7fff001fef31 = t481;
    *(uint64_t*)0x7fff001fef30 = v5486;

    // 0x1423b6c81: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t482;
    *(uint8_t*)0x7fff001fef66 = t483;
    *(uint8_t*)0x7fff001fef65 = t484;
    *(uint8_t*)0x7fff001fef64 = t485;
    *(uint8_t*)0x7fff001fef63 = t486;
    *(uint8_t*)0x7fff001fef62 = t487;
    *(uint8_t*)0x7fff001fef61 = t488;
    *(uint64_t*)0x7fff001fef60 = v5535;

    // 0x1423b6c9d: movzx ecx, bl
    *(bytes<0>*)<sym> = t489;
    *(bytes<0>*)<sym> = t490;

    // 0x1423b6ce1: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t491;
    *(uint8_t*)0x7fff001fefb6 = t492;
    *(uint8_t*)0x7fff001fefb5 = t493;
    *(uint8_t*)0x7fff001fefb4 = t494;
    *(uint8_t*)0x7fff001fefb3 = t495;
    *(uint8_t*)0x7fff001fefb2 = t496;
    *(uint8_t*)0x7fff001fefb1 = t497;
    *(uint64_t*)0x7fff001fefb0 = v6149;

    // 0x1423b6d25: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t498;
    *(uint8_t*)0x7fff001fefde = t499;
    *(uint8_t*)0x7fff001fefdd = t500;
    *(uint8_t*)0x7fff001fefdc = t501;
    *(uint8_t*)0x7fff001fefdb = t502;
    *(uint8_t*)0x7fff001fefda = t503;
    *(uint8_t*)0x7fff001fefd9 = t504;
    *(uint64_t*)0x7fff001fefd8 = v6214;

    // 0x14044cb1e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xcb;
    *(uint64_t*)0x7fff001fee38 = 0x14044cb23;

    // 0x14044cb2b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xcb;
    *(uint64_t*)0x7fff001feff8 = 0x14044cb2f;

    // 0x4650545b62921b7e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t505;
    *(uint8_t*)0x4650545b62921b7e = t505;

    // 0x4650545b62921b80: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t506;
    *(uint8_t*)0x4650545b62921b7e = t506;

    // 0x4650545b62921b82: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t507;
    *(uint8_t*)0x4650545b62921b7e = t507;

    // 0x4650545b62921b84: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t508;
    *(uint8_t*)0x4650545b62921b7e = t508;

    // 0x4650545b62921b86: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t509;
    *(uint8_t*)0x4650545b62921b7e = t509;

    // 0x4650545b62921b88: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t510;
    *(uint8_t*)0x4650545b62921b7e = t510;

    // 0x4650545b62921b8a: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t511;
    *(uint8_t*)0x4650545b62921b7e = t511;

    // 0x4650545b62921b8c: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t512;
    *(uint8_t*)0x4650545b62921b7e = t512;

    // 0x4650545b62921b8e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t513;
    *(uint8_t*)0x4650545b62921b7e = t513;

    // 0x4650545b62921b90: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t514;
    *(uint8_t*)0x4650545b62921b7e = t514;

    // 0x4650545b62921b92: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t515;
    *(uint8_t*)0x4650545b62921b7e = t515;

    // 0x4650545b62921b94: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t516;
    *(uint8_t*)0x4650545b62921b7e = t516;

    // 0x4650545b62921b96: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t517;
    *(uint8_t*)0x4650545b62921b7e = t517;

    // 0x4650545b62921b98: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t518;
    *(uint8_t*)0x4650545b62921b7e = t518;

    // 0x4650545b62921b9a: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t519;
    *(uint8_t*)0x4650545b62921b7e = t519;

    // 0x4650545b62921b9c: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t520;
    *(uint8_t*)0x4650545b62921b7e = t520;

    // 0x4650545b62921b9e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t521;
    *(uint8_t*)0x4650545b62921b7e = t521;

    // 0x4650545b62921ba0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t522;
    *(uint8_t*)0x4650545b62921b7e = t522;

    // 0x4650545b62921ba2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t523;
    *(uint8_t*)0x4650545b62921b7e = t523;

    // 0x4650545b62921ba4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t524;
    *(uint8_t*)0x4650545b62921b7e = t524;

    // 0x4650545b62921ba6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t525;
    *(uint8_t*)0x4650545b62921b7e = t525;

    // 0x4650545b62921ba8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t526;
    *(uint8_t*)0x4650545b62921b7e = t526;

    // 0x4650545b62921baa: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t527;
    *(uint8_t*)0x4650545b62921b7e = t527;

    // 0x4650545b62921bac: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t528;
    *(uint8_t*)0x4650545b62921b7e = t528;

    // 0x4650545b62921bae: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t529;
    *(uint8_t*)0x4650545b62921b7e = t529;

    // 0x4650545b62921bb0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t530;
    *(uint8_t*)0x4650545b62921b7e = t530;

    // 0x4650545b62921bb2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t531;
    *(uint8_t*)0x4650545b62921b7e = t531;

    // 0x4650545b62921bb4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t532;
    *(uint8_t*)0x4650545b62921b7e = t532;

    // 0x4650545b62921bb6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t533;
    *(uint8_t*)0x4650545b62921b7e = t533;

    // 0x4650545b62921bb8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t534;
    *(uint8_t*)0x4650545b62921b7e = t534;

    // 0x4650545b62921bba: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t535;
    *(uint8_t*)0x4650545b62921b7e = t535;

    // 0x4650545b62921bbc: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t536;
    *(uint8_t*)0x4650545b62921b7e = t536;

    // 0x4650545b62921bbe: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t537;
    *(uint8_t*)0x4650545b62921b7e = t537;

    // 0x4650545b62921bc0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t538;
    *(uint8_t*)0x4650545b62921b7e = t538;

    // 0x4650545b62921bc2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t539;
    *(uint8_t*)0x4650545b62921b7e = t539;

    // 0x4650545b62921bc4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t540;
    *(uint8_t*)0x4650545b62921b7e = t540;

    // 0x4650545b62921bc6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t541;
    *(uint8_t*)0x4650545b62921b7e = t541;

    // 0x4650545b62921bc8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t542;
    *(uint8_t*)0x4650545b62921b7e = t542;

    // 0x4650545b62921bca: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t543;
    *(uint8_t*)0x4650545b62921b7e = t543;

    // 0x4650545b62921bcc: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t544;
    *(uint8_t*)0x4650545b62921b7e = t544;

    // 0x4650545b62921bce: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t545;
    *(uint8_t*)0x4650545b62921b7e = t545;

    // 0x4650545b62921bd0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t546;
    *(uint8_t*)0x4650545b62921b7e = t546;

    // 0x4650545b62921bd2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t547;
    *(uint8_t*)0x4650545b62921b7e = t547;
```
