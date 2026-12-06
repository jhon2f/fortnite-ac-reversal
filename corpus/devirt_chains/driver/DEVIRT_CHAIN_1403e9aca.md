# Devirtualized pseudocode — chain driver_1403e9aca

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e9aca` |
| seed | `0x33dab687cf5dd3d7` |
| insns_emulated | `2528` |
| expected_insns | `2467` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14039420d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2222 |
| raw mem_writes | 2612 |
| stmts after lifting | 4834 |
| constant-only writes before fold | 3259 |
| constant-only writes after fold  | 3259 |
| byte-stores coalesced | 251 |
| stmts killed by DCE | 1790 |
| CSE duplicate RHS avoided | 30 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff540
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3588)
    t2 = zext<?>(v3591)
    t3 = zext<?>(v3599)
    t4 = zext<?>(v3607)
    t5 = zext<?>(v3621)
    t6 = (v3600 + (v3622 * 0x8))
    t7 = concat(0x0, (((~(v3640) & ~(v3644)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v3648)
    t9 = zext<?>(v3663)
   t10 = (v3672 << 0x22)
   t11 = (v3674 | v3629)
   t12 = (v3727 & v3681)
   t13 = zext<?>(v3938)
   t14 = (v3764 + v3681)
   t15 = (v3948 & v3747)
   t16 = zext<?>(v4144)
   t17 = (v3946 & v3747)
   t18 = zext<?>(v4168)
   t19 = zext<?>(v4185)
   t20 = (v4186 << 0x23)
   t21 = (v4194 | v4153)
   t22 = zext<?>(v4210)
   t23 = zext<?>(v4213)
   t24 = zext<?>(v4224)
   t25 = zext<?>(v4234)
   t26 = zext<?>(v4243)
   t27 = (v4253 - v4201)
   t28 = zext<?>(v4263)
   t29 = zext<?>(v4266)
   t30 = concat(extract<63:16>(v4267), (extract<15:0>(v4266) - (0xffff + zext<?>(v4276))))
   t31 = concat(extract<63:16>(v4267), ((extract<15:0>(v4266) - (0xffff + zext<?>(v4276))) - zext<?>(v4292)))
   t32 = zext<?>(v4306)
   t33 = zext<?>(v4315)
   t34 = zext<?>(v4323)
   t35 = concat(extract<63:8>(v4333), (extract<7:0>(v3648) & extract<7:0>(v4323)))
   t36 = concat(extract<63:8>(v4333), ((extract<7:0>(v3648) & extract<7:0>(v4323)) ^ extract<7:0>(v4323)))
   t37 = zext<?>(v4349)
   t38 = (v4354 ^ v4352)
   t39 = (v4356 * v4352)
   t40 = (v4367 >> 0x3c)
   t41 = (v4376 >> 0x20)
   t42 = (v4378 >> (zext<64>(extract<7:0>(v4369)) & 0x3f))
   t43 = (v4385 ^ v4363)
   t44 = (v4401 ^ v4399)
   t45 = (v4403 * v4399)
   t46 = (v4414 >> 0x3c)
   t47 = (v4423 >> 0x20)
   t48 = (v4425 >> (zext<64>(extract<7:0>(v4416)) & 0x3f))
   t49 = (v4392 * v4352)
   t50 = (v4432 ^ v4410)
   t51 = (v4443 * v4399)
   t52 = (v4439 ^ v4450)
   t53 = (v4463 ^ v4461)
   t54 = (v4465 * v4461)
   t55 = (v4476 >> 0x3c)
   t56 = (v4485 >> 0x20)
   t57 = (v4487 >> (zext<64>(extract<7:0>(v4478)) & 0x3f))
   t58 = (v4501 ^ v4454)
   t59 = (v4494 ^ v4472)
   t60 = (v4510 * v4461)
   t61 = (v4517 ^ v4450)
   t62 = (v4528 ^ v4521)
   t63 = (v4530 | v4503)
   t64 = (v4350 ^ v4544)
   t65 = (v4546 * v4544)
   t66 = (v4557 >> 0x3c)
   t67 = (v4566 >> 0x20)
   t68 = (v4568 >> (zext<64>(extract<7:0>(v4559)) & 0x3f))
   t69 = (v4575 ^ v4553)
   t70 = (v4582 * v4544)
   t71 = (v4589 ^ v4450)
   t72 = (v4600 ^ v4593)
   t73 = (v4602 | v4537)
   t74 = concat(extract<63:8>(v4450), ((v4614 == 0) ? 0x1 : 0x0))
   t75 = concat(extract<63:8>(v4333), ~(((extract<7:0>(v3648) & extract<7:0>(v4323)) ^ extract<7:0>(v4323))))
   t76 = concat(extract<63:8>(v4450), (((v4614 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3648) & extract<7:0>(v4323)) ^ extract<7:0>(v4323)))))
   t77 = concat(extract<63:8>(v4758), (extract<7:0>(v3648) & (((v4614 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3648) & extract<7:0>(v4323)) ^ extract<7:0>(v4323))))))
   t78 = concat(extract<63:8>(v4758), ((extract<7:0>(v3648) & (((v4614 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3648) & extract<7:0>(v4323)) ^ extract<7:0>(v4323))))) ^ (((v4614 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3648) & extract<7:0>(v4323)) ^ extract<7:0>(v4323))))))
   t79 = concat(extract<63:8>(v4758), (((extract<7:0>(v3648) & (((v4614 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3648) & extract<7:0>(v4323)) ^ extract<7:0>(v4323))))) ^ (((v4614 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3648) & extract<7:0>(v4323)) ^ extract<7:0>(v4323))))) ^ 0x1))
   t80 = zext<?>(v4789)
   t81 = (v4790 | v3150)
   t82 = concat(extract<63:8>(v4331), 0x0)
   t83 = (v5045 * v4255)
   t84 = (v5058 - v4201)
   t85 = (v5052 + v4201)
   t86 = (v5060 - v5052)
   t87 = concat(0xfdefefddefffff, (0x1 & v4778))
   t88 = zext<?>(v7673)
   t89 = zext<?>(v7676)
   t90 = (v7364 * v7677)
   t91 = (v7684 + v7296)
   t92 = (v7709 - v7688)
   t93 = (v7723 * v3373)
   t94 = (v7725 - v7688)
   t95 = (v7729 - v7719)
   t96 = (v7711 - v7719)
   t97 = (v7719 + v7688)
   t98 = (v8002 * v8004)
   t99 = concat(extract<63:8>(v8111), 0x0)
  t100 = concat(extract<63:8>(v8122), v4788)
  t101 = concat(0x0, (((~(v8134) & ~(v8138)) == 1) ? 0x1 : 0x0))
  t102 = concat(0x0, ((((~(v8134) & ~(v8138)) == 1) ? 0x1 : 0x0) << 0x5))
  t103 = concat(extract<63:8>(v8122), (v4788 & 0x1f))
  t104 = concat(extract<63:8>(v8122), ((v4788 & 0x1f) | ((((~(v8134) & ~(v8138)) == 1) ? 0x1 : 0x0) << 0x5)))
  t105 = (v8192 & 0xffffffffffffff00)
  t106 = zext<?>(v8202)
  t107 = (v8203 | v8194)
  t108 = (v8190 - v8205)
  t109 = (v8220 + v8205)
  t110 = (v8562 * v8564)
  t111 = (v8633 * v8635)
  t112 = (v8780 - v8773)
  t113 = (v8790 + v8782)
  t114 = (v8806 + v8800)
  t115 = zext<?>(v9295)
  t116 = zext<?>(v9506)
  t117 = zext<?>(v9567)
  t118 = zext<?>(v9898)
  t119 = zext<?>(v9989)
  t120 = zext<?>(v10313)
  t121 = (v12421 ^ v12417)
  t122 = (v12423 * v12417)
  t123 = (v12434 >> 0x3c)
  t124 = (v12443 >> 0x20)
  t125 = (v12445 >> (zext<64>(extract<7:0>(v12436)) & 0x3f))
  t126 = (v12452 ^ v12430)
  t127 = (v12470 * v12417)
  t128 = (v12483 ^ v12481)
  t129 = (v12485 * v12481)
  t130 = (v12496 >> 0x3c)
  t131 = (v12505 >> 0x20)
  t132 = (v12507 >> (zext<64>(extract<7:0>(v12498)) & 0x3f))
  t133 = (v12514 ^ v12492)
  t134 = (v12521 * v12481)
  t135 = (v12477 ^ v12528)
  t136 = (v12541 ^ v12539)
  t137 = (v12543 * v12539)
  t138 = (v12554 >> 0x3c)
  t139 = (v12563 >> 0x20)
  t140 = (v12565 >> (zext<64>(extract<7:0>(v12556)) & 0x3f))
  t141 = (v12579 ^ v12532)
  t142 = (v12572 ^ v12550)
  t143 = (v12601 * v12539)
  t144 = (v12608 ^ v12528)
  t145 = (v12619 ^ v12612)
  t146 = concat(0x0, ((v12633 == 1) ? 0x1 : 0x0))
  t147 = (v12650 ^ v12648)
  t148 = (v12652 * v12648)
  t149 = (v12663 >> 0x3c)
  t150 = (v12672 >> 0x20)
  t151 = (v12674 >> (zext<64>(extract<7:0>(v12665)) & 0x3f))
  t152 = (v12681 ^ v12659)
  t153 = (v12718 * v12648)
  t154 = (v12725 ^ v12528)
  t155 = (v12736 ^ v12729)
  t156 = (v12628 | v12588)
  t157 = (v12756 | v12738)
  t158 = concat(0x0, ((v12775 == 0) ? 0x1 : 0x0))
  t159 = (v14212 - v14203)
  t160 = (v14214 + v14222)
  t161 = (v14239 | v12581)
  t162 = concat(0x0, ((v14246 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v14252)
  t164 = (v14253 | v10273)
  t165 = (v14298 * v14224)
  t166 = -(v14300)
  t167 = (v14306 - v14203)
  t168 = (v14314 + v14222)
  t169 = (v14334 - v14300)
  t170 = (v14300 + v14203)
  t171 = (v14366 + v14358)
  t172 = zext<?>(v14437)
  t173 = (v14440 * v14438)
  t174 = (v14858 * v14291)
  t175 = (v14870 - v14866)
  t176 = (v14866 + v14839)
  t177 = (v14913 - v14886)
  t178 = (v14940 + v14932)
  t179 = (v14958 + v14950)
  t180 = (v15011 * v15013)
  t181 = -(v15271)
  t182 = zext<?>(v15416)
  t183 = (v15424 * v15273)
  t184 = (v15431 + v15271)
  t185 = (v15454 * v15456)
  t186 = extract<63:56>(v2048)
  t187 = extract<55:48>(v2048)
  t188 = extract<47:40>(v2048)
  t189 = extract<39:32>(v2048)
  t190 = extract<31:24>(v2048)
  t191 = extract<23:16>(v2048)
  t192 = extract<15:8>(v2048)
  t193 = extract<63:56>(v2050)
  t194 = extract<55:48>(v2050)
  t195 = extract<47:40>(v2050)
  t196 = extract<39:32>(v2050)
  t197 = extract<31:24>(v2050)
  t198 = extract<23:16>(v2050)
  t199 = extract<15:8>(v2050)
  t200 = extract<63:56>(v2054)
  t201 = extract<55:48>(v2054)
  t202 = extract<47:40>(v2054)
  t203 = extract<39:32>(v2054)
  t204 = extract<31:24>(v2054)
  t205 = extract<23:16>(v2054)
  t206 = extract<15:8>(v2054)
  t207 = extract<63:56>(v2058)
  t208 = extract<55:48>(v2058)
  t209 = extract<47:40>(v2058)
  t210 = extract<39:32>(v2058)
  t211 = extract<31:24>(v2058)
  t212 = extract<23:16>(v2058)
  t213 = extract<15:8>(v2058)
  t214 = extract<63:56>(v2056)
  t215 = extract<55:48>(v2056)
  t216 = extract<47:40>(v2056)
  t217 = extract<39:32>(v2056)
  t218 = extract<31:24>(v2056)
  t219 = extract<23:16>(v2056)
  t220 = extract<15:8>(v2056)
  t221 = extract<63:56>(v2051)
  t222 = extract<55:48>(v2051)
  t223 = extract<47:40>(v2051)
  t224 = extract<39:32>(v2051)
  t225 = extract<31:24>(v2051)
  t226 = extract<23:16>(v2051)
  t227 = extract<15:8>(v2051)
  t228 = extract<63:56>(v2053)
  t229 = extract<55:48>(v2053)
  t230 = extract<47:40>(v2053)
  t231 = extract<39:32>(v2053)
  t232 = extract<31:24>(v2053)
  t233 = extract<23:16>(v2053)
  t234 = extract<15:8>(v2053)
  t235 = extract<63:56>(v2055)
  t236 = extract<55:48>(v2055)
  t237 = extract<47:40>(v2055)
  t238 = extract<39:32>(v2055)
  t239 = extract<31:24>(v2055)
  t240 = extract<23:16>(v2055)
  t241 = extract<15:8>(v2055)
  t242 = extract<63:56>(v2057)
  t243 = extract<55:48>(v2057)
  t244 = extract<47:40>(v2057)
  t245 = extract<39:32>(v2057)
  t246 = extract<31:24>(v2057)
  t247 = extract<23:16>(v2057)
  t248 = extract<15:8>(v2057)
  t249 = extract<63:56>(v2403)
  t250 = extract<55:48>(v2403)
  t251 = extract<47:40>(v2403)
  t252 = extract<39:32>(v2403)
  t253 = extract<31:24>(v2403)
  t254 = extract<23:16>(v2403)
  t255 = extract<15:8>(v2403)
  t256 = extract<63:56>(v2059)
  t257 = extract<55:48>(v2059)
  t258 = extract<47:40>(v2059)
  t259 = extract<39:32>(v2059)
  t260 = extract<31:24>(v2059)
  t261 = extract<23:16>(v2059)
  t262 = extract<15:8>(v2059)
  t263 = extract<63:56>(v2049)
  t264 = extract<55:48>(v2049)
  t265 = extract<47:40>(v2049)
  t266 = extract<39:32>(v2049)
  t267 = extract<31:24>(v2049)
  t268 = extract<23:16>(v2049)
  t269 = extract<15:8>(v2049)
  t270 = extract<63:56>(v3255)
  t271 = extract<55:48>(v3255)
  t272 = extract<47:40>(v3255)
  t273 = extract<39:32>(v3255)
  t274 = extract<31:24>(v3255)
  t275 = extract<23:16>(v3255)
  t276 = extract<15:8>(v3255)
  t277 = extract<63:56>(v3280)
  t278 = extract<55:48>(v3280)
  t279 = extract<47:40>(v3280)
  t280 = extract<39:32>(v3280)
  t281 = extract<31:24>(v3280)
  t282 = extract<23:16>(v3280)
  t283 = extract<15:8>(v3280)
  t284 = extract<63:56>(v3306)
  t285 = extract<55:48>(v3306)
  t286 = extract<47:40>(v3306)
  t287 = extract<39:32>(v3306)
  t288 = extract<31:24>(v3306)
  t289 = extract<23:16>(v3306)
  t290 = extract<15:8>(v3306)
  t291 = extract<63:56>(v3334)
  t292 = extract<55:48>(v3334)
  t293 = extract<47:40>(v3334)
  t294 = extract<39:32>(v3334)
  t295 = extract<31:24>(v3334)
  t296 = extract<23:16>(v3334)
  t297 = extract<15:8>(v3334)
  t298 = extract<63:56>(v3347)
  t299 = extract<55:48>(v3347)
  t300 = extract<47:40>(v3347)
  t301 = extract<39:32>(v3347)
  t302 = extract<31:24>(v3347)
  t303 = extract<23:16>(v3347)
  t304 = extract<15:8>(v3347)
  t305 = extract<63:56>(v3360)
  t306 = extract<55:48>(v3360)
  t307 = extract<47:40>(v3360)
  t308 = extract<39:32>(v3360)
  t309 = extract<31:24>(v3360)
  t310 = extract<23:16>(v3360)
  t311 = extract<15:8>(v3360)
  t312 = extract<63:56>(v3373)
  t313 = extract<55:48>(v3373)
  t314 = extract<47:40>(v3373)
  t315 = extract<39:32>(v3373)
  t316 = extract<31:24>(v3373)
  t317 = extract<23:16>(v3373)
  t318 = extract<15:8>(v3373)
  t319 = extract<63:56>(v3386)
  t320 = extract<55:48>(v3386)
  t321 = extract<47:40>(v3386)
  t322 = extract<39:32>(v3386)
  t323 = extract<31:24>(v3386)
  t324 = extract<23:16>(v3386)
  t325 = extract<15:8>(v3386)
  t326 = extract<63:56>(v3399)
  t327 = extract<55:48>(v3399)
  t328 = extract<47:40>(v3399)
  t329 = extract<39:32>(v3399)
  t330 = extract<31:24>(v3399)
  t331 = extract<23:16>(v3399)
  t332 = extract<15:8>(v3399)
  t333 = extract<63:56>(v3412)
  t334 = extract<55:48>(v3412)
  t335 = extract<47:40>(v3412)
  t336 = extract<39:32>(v3412)
  t337 = extract<31:24>(v3412)
  t338 = extract<23:16>(v3412)
  t339 = extract<15:8>(v3412)
  t340 = extract<31:0>(v3586)
  t341 = (v3588 & 0x1ffff)
  t342 = (v3591 << 0x3)
  t343 = extract<63:56>(v3319)
  t344 = extract<55:48>(v3319)
  t345 = extract<47:40>(v3319)
  t346 = extract<39:32>(v3319)
  t347 = extract<31:24>(v3319)
  t348 = extract<23:16>(v3319)
  t349 = extract<15:8>(v3319)
  t350 = (v3607 & 0x7ffe0000)
  t351 = (v3600 - v3629)
  t352 = (extract<31:0>(v3586) >> 0x1f)
  t353 = extract<31:24>(v3648)
  t354 = extract<23:16>(v3648)
  t355 = extract<15:8>(v3648)
  t356 = (extract<31:0>(v3646) + v3648)
  t357 = extract<63:56>(v3729)
  t358 = extract<55:48>(v3729)
  t359 = extract<47:40>(v3729)
  t360 = extract<39:32>(v3729)
  t361 = extract<31:24>(v3729)
  t362 = extract<23:16>(v3729)
  t363 = extract<15:8>(v3729)
  t364 = (v3663 >> 0x1)
  t365 = (v3956 - v3729)
  t366 = ((v3938 + 0xd271e3f) + zext<?>(v4138))
  t367 = (v4153 - v3956)
  t368 = (v4144 + zext<?>(v4162))
  t369 = (v4168 - 0x1201d00)
  t370 = extract<31:0>(v4208)
  t371 = -(v4210)
  t372 = (v4213 & 0x1ffff)
  t373 = (0x100 - extract<31:0>(v4208))
  t374 = (v4234 & 0x1ffff)
  t375 = (v4263 >> 0x11)
  t376 = (v4224 - 0x1)
  t377 = (v4243 - v4224)
  t378 = -(extract<31:0>(v4298))
  t379 = (v4306 >> 0xe)
  t380 = (v4315 & 0x1)
  t381 = extract<31:0>(v4767)
  t382 = (((extract<7:0>(v3648) & (((v4614 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3648) & extract<7:0>(v4323)) ^ extract<7:0>(v4323))))) ^ (((v4614 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3648) & extract<7:0>(v4323)) ^ extract<7:0>(v4323))))) ^ 0x1)
  t383 = zext<?>(v4788)
  t384 = extract<63:56>(v4790)
  t385 = extract<55:48>(v4790)
  t386 = extract<47:40>(v4790)
  t387 = extract<39:32>(v4790)
  t388 = extract<31:24>(v4789)
  t389 = extract<23:16>(v4789)
  t390 = extract<15:8>(v4789)
  t391 = (0x1 & v4778)
  t392 = zext<?>(v7672)
  t393 = (v7673 & 0x1)
  t394 = extract<63:56>(v7811)
  t395 = extract<55:48>(v7811)
  t396 = extract<47:40>(v7811)
  t397 = extract<39:32>(v7811)
  t398 = extract<31:24>(v7811)
  t399 = extract<23:16>(v7811)
  t400 = extract<15:8>(v7811)
  t401 = extract<63:56>(v7948)
  t402 = extract<55:48>(v7948)
  t403 = extract<47:40>(v7948)
  t404 = extract<39:32>(v7948)
  t405 = extract<31:24>(v7948)
  t406 = extract<23:16>(v7948)
  t407 = extract<15:8>(v7948)
  t408 = -(v4788)
  t409 = ((v4788 & 0x1f) | ((((~(v8134) & ~(v8138)) == 1) ? 0x1 : 0x0) << 0x5))
  t410 = zext<?>(v8201)
  t411 = extract<63:56>(v8224)
  t412 = extract<55:48>(v8224)
  t413 = extract<47:40>(v8224)
  t414 = extract<39:32>(v8224)
  t415 = extract<31:24>(v8224)
  t416 = extract<23:16>(v8224)
  t417 = extract<15:8>(v8224)
  t418 = extract<63:56>(v8645)
  t419 = extract<55:48>(v8645)
  t420 = extract<47:40>(v8645)
  t421 = extract<39:32>(v8645)
  t422 = extract<31:24>(v8645)
  t423 = extract<23:16>(v8645)
  t424 = extract<15:8>(v8645)
  t425 = extract<63:56>(v8814)
  t426 = extract<55:48>(v8814)
  t427 = extract<47:40>(v8814)
  t428 = extract<39:32>(v8814)
  t429 = extract<31:24>(v8814)
  t430 = extract<23:16>(v8814)
  t431 = extract<15:8>(v8814)
  t432 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v8823, v8824, v8825, v8826, v8827, v8828, v8829, v8830)
  t433 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v8654, v8655, v8656, v8657, v8658, v8659, v8660, v8661)
  t434 = concat(v8233, v8234, v8235, v8236, v8237, v8238, v8239, v8240, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t435 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v7957, v7958, v7959, v7960, v7961, v7962, v7963, v7964)
  t436 = concat(v7833, v7834, v7835, v7836, v7837, v7838, v7839, v7840, v7822, v7823, v7824, v7825, v7826, v7827, v7828, v7829)
  t437 = extract<63:56>(v9205)
  t438 = extract<55:48>(v9205)
  t439 = extract<47:40>(v9205)
  t440 = extract<39:32>(v9205)
  t441 = extract<31:24>(v9205)
  t442 = extract<23:16>(v9205)
  t443 = extract<15:8>(v9205)
  t444 = extract<63:56>(v10139)
  t445 = extract<55:48>(v10139)
  t446 = extract<47:40>(v10139)
  t447 = extract<39:32>(v10139)
  t448 = extract<31:24>(v10139)
  t449 = extract<23:16>(v10139)
  t450 = extract<15:8>(v10139)
  t451 = extract<31:0>(v7948)
  t452 = extract<63:56>(v10314)
  t453 = extract<55:48>(v10314)
  t454 = extract<47:40>(v10314)
  t455 = extract<39:32>(v10314)
  t456 = extract<63:56>(v10394)
  t457 = extract<55:48>(v10394)
  t458 = extract<47:40>(v10394)
  t459 = extract<39:32>(v10394)
  t460 = extract<31:24>(v10394)
  t461 = extract<23:16>(v10394)
  t462 = extract<15:8>(v10394)
  t463 = extract<63:56>(v10446)
  t464 = extract<55:48>(v10446)
  t465 = extract<47:40>(v10446)
  t466 = extract<39:32>(v10446)
  t467 = extract<31:24>(v10446)
  t468 = extract<23:16>(v10446)
  t469 = extract<15:8>(v10446)
  t470 = extract<63:56>(v12581)
  t471 = extract<55:48>(v12581)
  t472 = extract<47:40>(v12581)
  t473 = extract<39:32>(v12581)
  t474 = extract<31:24>(v12581)
  t475 = extract<23:16>(v12581)
  t476 = extract<15:8>(v12581)
  t477 = extract<63:56>(v12738)
  t478 = extract<55:48>(v12738)
  t479 = extract<47:40>(v12738)
  t480 = extract<39:32>(v12738)
  t481 = extract<31:24>(v12738)
  t482 = extract<23:16>(v12738)
  t483 = extract<15:8>(v12738)
  t484 = (extract<31:0>(v14250) & extract<31:0>(v14248))
  t485 = extract<63:56>(v14269)
  t486 = extract<55:48>(v14269)
  t487 = extract<47:40>(v14269)
  t488 = extract<39:32>(v14269)
  t489 = extract<31:24>(v14269)
  t490 = extract<23:16>(v14269)
  t491 = extract<15:8>(v14269)
  t492 = extract<63:56>(v14387)
  t493 = extract<55:48>(v14387)
  t494 = extract<47:40>(v14387)
  t495 = extract<39:32>(v14387)
  t496 = extract<31:24>(v14387)
  t497 = extract<23:16>(v14387)
  t498 = extract<15:8>(v14387)
  t499 = extract<31:0>(v14210)
  t500 = extract<63:56>(v15305)
  t501 = extract<55:48>(v15305)
  t502 = extract<47:40>(v15305)
  t503 = extract<39:32>(v15305)
  t504 = extract<31:24>(v15305)
  t505 = extract<23:16>(v15305)
  t506 = extract<15:8>(v15305)
  t507 = extract<63:56>(v14972)
  t508 = extract<55:48>(v14972)
  t509 = extract<47:40>(v14972)
  t510 = extract<39:32>(v14972)
  t511 = extract<31:24>(v14972)
  t512 = extract<23:16>(v14972)
  t513 = extract<15:8>(v14972)
  t514 = (extract<31:0>(v15414) & 0x1)
  t515 = extract<63:56>(v15435)
  t516 = extract<55:48>(v15435)
  t517 = extract<47:40>(v15435)
  t518 = extract<39:32>(v15435)
  t519 = extract<31:24>(v15435)
  t520 = extract<23:16>(v15435)
  t521 = extract<15:8>(v15435)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418c2608: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bdcdaf: mov rbp, rsp
    rbp = v2770;

    // 0x140bdcdb9: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x140bdcdc1: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140bdcdc9: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140bdce0b: mov r9, r11
    r9 = v2794;

    // 0x140bdce0e: xor r9, r8
    r9 = v2843;

    // 0x140bdce15: mov rcx, r9
    rcx = v2854;

    // 0x140bdce1c: mov rdx, r9
    rdx = v2854;

    // 0x140bdce3a: mov r9, r11
    r9 = v2794;

    // 0x140bdce3d: xor r9, r8
    r9 = v2902;

    // 0x140bdce44: mov rcx, r9
    rcx = v2913;

    // 0x140bdce4b: mov r10, r9
    r10 = v2913;

    // 0x140bdce5f: mov r14, r10
    r14 = v2949;

    // 0x140bdce79: mov r9, r11
    r9 = v2794;

    // 0x140bdce7c: xor r9, rdx
    r9 = v2971;

    // 0x140bdce83: mov rcx, r9
    rcx = v2982;

    // 0x140bdce8a: mov r10, r9
    r10 = v2982;

    // 0x140bdceb1: or rcx, r8
    rcx = v2964;

    // 0x140bdcec1: mov r9, r11
    r9 = v2794;

    // 0x140bdcec4: xor r9, r8
    r9 = v3065;

    // 0x140bdcecb: mov rcx, r9
    rcx = v3076;

    // 0x140bdced2: mov r10, r9
    r10 = v3076;

    // 0x140bdced9: shr r10, cl
    r10 = v3091;

    // 0x140bdcef3: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140bdcf0c: imul rdi, rcx
    rdi = v2883;

    // 0x140bdcf43: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140bdcf53: add rsi, rax
    rsi = v3236;

    // 0x140bdcf56: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140bdcf6e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140bdcf7a: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x140bdcf82: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140bdcf8e: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140bdcf9d: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140bdcfac: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140bdcfbb: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140bdcfca: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140bdcfd9: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140bdcfe8: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140bdd011: mov r8, rcx
    r8 = v3427;

    // 0x140bdd034: mov rsi, r10
    rsi = v3487;

    // 0x140bdd046: add rsi, rax
    rsi = v3500;

    // 0x140bdd049: mov r9, rsi
    r9 = v3515;

    // 0x140bdd04c: add rsi, rdx
    rsi = v3480;

    // 0x140bdd067: mov r15, rsi
    r15 = v3525;

    // 0x140bdd076: mov rax, rdi
    rax = v3319;

    // 0x140bdd079: mov edx, eax
    rdx = t1;

    // 0x140bdd07b: and edx, esi
    rdx = t2;

    // 0x140bdd07d: shl edx, 3
    rdx = t3;

    // 0x140bdd080: mov esi, eax
    rsi = t4;

    // 0x140bdd089: and esi, 0x7ffe0000
    rsi = t5;

    // 0x140bdd08f: lea r13, [rdx + rsi*8]
    r13 = t6;

    // 0x140bdd098: seta bl
    rbx = t7;

    // 0x140bdd09b: shr eax, 0x1f
    rax = t8;

    // 0x140bdd0a1: add ebx, eax
    rbx = t9;

    // 0x140bdd0a3: mov rdi, rbx
    rdi = v3664;

    // 0x140bdd0a6: shl rdi, 0x22
    rdi = t10;

    // 0x140bdd0aa: or rdi, r13
    rdi = t11;

    // 0x140bdd0b7: lea r14, [r15 + rdx]
    r14 = v3688;

    // 0x140bdd0c8: mov r9, r13
    r9 = v3694;

    // 0x140bdd0e2: and rax, rdi
    rax = t12;

    // 0x140bdd0f6: add r15, r11
    r15 = v2794;

    // 0x140bdd0f9: add r15, rdx
    r15 = v3719;

    // 0x140bdd103: mov rsi, r11
    rsi = v2794;

    // 0x140bdd12f: mov r9, rax
    r9 = v3831;

    // 0x140bdd147: add rax, r8
    rax = v3869;

    // 0x140bdd14e: add r10, rax
    r10 = v3877;

    // 0x140bdd151: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3465;

    // 0x140bdd159: mov rax, qword ptr [rbp - 0x88]
    rax = v3427;

    // 0x140bdd16b: add r8, rcx
    r8 = v3902;

    // 0x140bdd16e: add r8, r10
    r8 = v3892;

    // 0x140bdd171: shr ebx, 1
    rbx = t13;

    // 0x140bdd173: lea rax, [r15 + rdi]
    rax = t14;

    // 0x140bdd177: add rdi, r11
    rdi = v3681;

    // 0x140bdd17a: and rdi, r12
    rdi = t15;

    // 0x140bdd17d: mov r11, qword ptr [rbp - 0x10]
    r11 = v3553;

    // 0x140bdd181: mov rcx, r11
    rcx = v3963;

    // 0x140bdd188: mov r10, rcx
    r10 = v3967;

    // 0x140bdd18d: mov r15, qword ptr [rbp - 0x18]
    r15 = v3535;

    // 0x140bdd1a8: add rdx, qword ptr [rbp - 0x98]
    rdx = v3719;

    // 0x140bdd1f2: adc ebx, esi
    rbx = t16;

    // 0x140bdd1f4: and rax, r12
    rax = t17;

    // 0x140bdd1fa: adc ebx, r10d
    rbx = t18;

    // 0x140bdd1fd: sub ebx, edx
    rbx = t18;

    // 0x140bdd1ff: sub ebx, ecx
    rbx = t19;

    // 0x140bdd201: shl rbx, 0x23
    rbx = t20;

    // 0x140bdd205: or rbx, rax
    rbx = t21;

    // 0x140bdd208: mov r15, qword ptr [rbp - 0x90]
    r15 = v3319;

    // 0x140bdd20f: mov eax, r15d
    rax = t22;

    // 0x140bdd212: neg eax
    rax = t23;

    // 0x140bdd219: and eax, edx
    rax = t24;

    // 0x140bdd220: sub ecx, r15d
    rcx = t25;

    // 0x140bdd223: and ecx, edx
    rcx = t26;

    // 0x140bdd22c: mov rdi, r12
    rdi = v4251;

    // 0x140bdd22f: sub rdi, rbx
    rdi = t27;

    // 0x140bdd232: mov edx, r15d
    rdx = t28;

    // 0x140bdd235: shr edx, 0x11
    rdx = t29;

    // 0x140bdd23b: sbb dx, -1
    rdx = t30;

    // 0x140bdd241: sbb dx, 0
    rdx = t31;

    // 0x140bdd245: neg edx
    rdx = t32;

    // 0x140bdd247: shr edx, 0xe
    rdx = t33;

    // 0x140bdd24a: and edx, 1
    rdx = t34;

    // 0x140bdd24d: mov esi, dword ptr [rbp - 0x28]
    rsi = t8;

    // 0x140bdd250: mov r8d, esi
    r8 = t8;

    // 0x140bdd253: and r8b, dl
    r8 = t35;

    // 0x140bdd256: xor r8b, dl
    r8 = t36;

    // 0x140bdd259: mov eax, r15d
    rax = t37;

    // 0x140bdd266: mov rdx, rax
    rdx = v4350;

    // 0x140bdd269: xor rdx, r10
    rdx = t38;

    // 0x140bdd26c: imul rdx, r10
    rdx = t39;

    // 0x140bdd270: mov rcx, rdx
    rcx = v4363;

    // 0x140bdd273: shr rcx, 0x3c
    rcx = t40;

    // 0x140bdd277: mov r9, rdx
    r9 = v4363;

    // 0x140bdd27a: shr r9, 0x20
    r9 = t41;

    // 0x140bdd27e: shr r9, cl
    r9 = t42;

    // 0x140bdd281: xor r9, rdx
    r9 = t43;

    // 0x140bdd28e: mov r14, rax
    r14 = v4350;

    // 0x140bdd291: xor r14, r11
    r14 = t44;

    // 0x140bdd294: imul r14, r11
    r14 = t45;

    // 0x140bdd298: mov rcx, r14
    rcx = v4410;

    // 0x140bdd29b: shr rcx, 0x3c
    rcx = t46;

    // 0x140bdd29f: mov rdx, r14
    rdx = v4410;

    // 0x140bdd2a2: shr rdx, 0x20
    rdx = t47;

    // 0x140bdd2a6: shr rdx, cl
    rdx = t48;

    // 0x140bdd2a9: imul r9, r10
    r9 = t49;

    // 0x140bdd2ad: xor rdx, r14
    rdx = t50;

    // 0x140bdd2b0: imul rdx, r11
    rdx = t51;

    // 0x140bdd2b4: xor r9, rdx
    r9 = t52;

    // 0x140bdd2c1: mov r11, rax
    r11 = v4350;

    // 0x140bdd2c4: xor r11, r10
    r11 = t53;

    // 0x140bdd2c7: imul r11, r10
    r11 = t54;

    // 0x140bdd2cb: mov rcx, r11
    rcx = v4472;

    // 0x140bdd2ce: shr rcx, 0x3c
    rcx = t55;

    // 0x140bdd2d2: mov r14, r11
    r14 = v4472;

    // 0x140bdd2d5: shr r14, 0x20
    r14 = t56;

    // 0x140bdd2d9: shr r14, cl
    r14 = t57;

    // 0x140bdd2e6: xor rcx, r9
    rcx = t58;

    // 0x140bdd2e9: xor r14, r11
    r14 = t59;

    // 0x140bdd2ec: imul r14, r10
    r14 = t60;

    // 0x140bdd2f0: xor r14, rdx
    r14 = t61;

    // 0x140bdd2fd: xor r9, r14
    r9 = t62;

    // 0x140bdd300: or r9, rcx
    r9 = t63;

    // 0x140bdd30d: xor rax, r10
    rax = t64;

    // 0x140bdd310: imul rax, r10
    rax = t65;

    // 0x140bdd314: mov rcx, rax
    rcx = v4553;

    // 0x140bdd317: shr rcx, 0x3c
    rcx = t66;

    // 0x140bdd31b: mov r11, rax
    r11 = v4553;

    // 0x140bdd31e: shr r11, 0x20
    r11 = t67;

    // 0x140bdd322: shr r11, cl
    r11 = t68;

    // 0x140bdd325: xor r11, rax
    r11 = t69;

    // 0x140bdd328: imul r11, r10
    r11 = t70;

    // 0x140bdd32c: xor r11, rdx
    r11 = t71;

    // 0x140bdd339: xor rax, r11
    rax = t72;

    // 0x140bdd33c: or rax, r9
    rax = t73;

    // 0x140bdd33f: setne dl
    rdx = t74;

    // 0x140bdd342: mov rax, qword ptr [rbp - 0x30]
    rax = v4003;

    // 0x140bdd34e: mov r14, qword ptr [rbp - 0x10]
    r14 = v3553;

    // 0x140bdd352: or r14, rax
    r14 = v4620;

    // 0x140bdd35f: mov r10, r14
    r10 = v4640;

    // 0x140bdd362: xor r10, r9
    r10 = v4647;

    // 0x140bdd369: mov rcx, r10
    rcx = v4658;

    // 0x140bdd370: mov rax, r10
    rax = v4658;

    // 0x140bdd38b: mov r10, r14
    r10 = v4640;

    // 0x140bdd38e: xor r10, r9
    r10 = v4698;

    // 0x140bdd395: mov rcx, r10
    rcx = v4709;

    // 0x140bdd39c: mov r11, r10
    r11 = v4709;

    // 0x140bdd3ad: not r8b
    r8 = t75;

    // 0x140bdd3b0: and dl, r8b
    rdx = t76;

    // 0x140bdd3b3: mov ecx, esi
    rcx = t8;

    // 0x140bdd3b5: and cl, dl
    rcx = t77;

    // 0x140bdd3b7: xor cl, dl
    rcx = t78;

    // 0x140bdd3bc: xor cl, 1
    rcx = t79;

    // 0x140bdd3bf: movzx edx, cl
    rdx = t80;

    // 0x140bdd3c9: or rdx, qword ptr [rbp - 0x40]
    rdx = t81;

    // 0x140bdd3e4: sete sil
    rsi = t82;

    // 0x140bdd3f6: mov r9, r14
    r9 = v4640;

    // 0x140bdd3f9: xor r9, r8
    r9 = v4843;

    // 0x140bdd400: mov rcx, r9
    rcx = v4854;

    // 0x140bdd407: mov r10, r9
    r10 = v4854;

    // 0x140bdd441: mov r9, r14
    r9 = v4640;

    // 0x140bdd444: xor r9, r8
    r9 = v4927;

    // 0x140bdd44b: mov rcx, r9
    rcx = v4938;

    // 0x140bdd44e: mov r11, r9
    r11 = v4938;

    // 0x140bdd497: or rax, rdx
    rax = v4803;

    // 0x140bdd49a: imul rax, rdi
    rax = t83;

    // 0x140bdd4a5: mov rcx, rsi
    rcx = v5056;

    // 0x140bdd4a8: sub rcx, rbx
    rcx = t84;

    // 0x140bdd4ab: lea rdx, [rax + rbx]
    rdx = t85;

    // 0x140bdd4af: sub rcx, rax
    rcx = t86;

    // 0x140bdd4b2: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3189;

    // 0x140bdd4cf: mov r13, qword ptr [rbp - 0x80]
    r13 = v2796;

    // 0x140bdd4d6: mov rcx, rsi
    rcx = v5056;

    // 0x140bdd4d9: mov r10, rsi
    r10 = v5056;

    // 0x140bdd4dc: mov r9, qword ptr [rbp - 0x20]
    r9 = v3321;

    // 0x140bdd4e3: mov rdx, rcx
    rdx = v5114;

    // 0x140bdd4fd: add rax, rsi
    rax = v5146;

    // 0x140bdd543: mov rdx, rcx
    rdx = v5114;

    // 0x140bdd55d: add rax, rsi
    rax = v5249;

    // 0x140bdd57f: mov rdx, rcx
    rdx = v5114;

    // 0x140bdd599: add rax, rsi
    rax = v5313;

    // 0x140bdd5bb: mov rdx, rcx
    rdx = v5114;

    // 0x140bdd5d5: add rax, rsi
    rax = v5377;

    // 0x140bdd5fa: mov rdx, rcx
    rdx = v5114;

    // 0x140bdd614: add rax, rsi
    rax = v5441;

    // 0x140bdd639: mov rdx, rcx
    rdx = v5114;

    // 0x140bdd653: add rax, rsi
    rax = v5505;

    // 0x140bdd678: mov rdx, rcx
    rdx = v5114;

    // 0x140bdd692: add rax, rsi
    rax = v5569;

    // 0x140bdd6b7: mov rdx, rcx
    rdx = v5114;

    // 0x140bdd6d1: add rax, rsi
    rax = v5633;

    // 0x140bdd70d: add rax, rdx
    rax = v5695;

    // 0x140bdd732: mov rdx, r12
    rdx = v4251;

    // 0x140bdd738: mov rcx, rdx
    rcx = v5737;

    // 0x140bdd73b: mov r8, rdx
    r8 = v5737;

    // 0x140bdd74e: mov rcx, r9
    rcx = v5112;

    // 0x140bdd768: mov r12, qword ptr [rbp - 0x78]
    r12 = v2794;

    // 0x140bdd776: mov r14, rax
    r14 = v5810;

    // 0x140bdd77d: add rcx, rdx
    rcx = v5798;

    // 0x140bdd7af: mov r8, r15
    r8 = v5873;

    // 0x140bdd7b2: xor r8, rdi
    r8 = v5875;

    // 0x140bdd7b9: mov rcx, r8
    rcx = v5886;

    // 0x140bdd7c0: mov rdx, r8
    rdx = v5886;

    // 0x140bdd7d7: mov r10, r15
    r10 = v5873;

    // 0x140bdd7da: xor r10, r8
    r10 = v5922;

    // 0x140bdd7e1: mov rcx, r10
    rcx = v5933;

    // 0x140bdd7e8: mov r9, r10
    r9 = v5933;

    // 0x140bdd81a: mov r10, r15
    r10 = v5873;

    // 0x140bdd81d: xor r10, r8
    r10 = v5995;

    // 0x140bdd824: mov rcx, r10
    rcx = v6006;

    // 0x140bdd82b: mov r11, r10
    r11 = v6006;

    // 0x140bdd868: mov r11, r15
    r11 = v5873;

    // 0x140bdd86b: xor r11, r10
    r11 = v6092;

    // 0x140bdd872: mov rcx, r11
    rcx = v6103;

    // 0x140bdd879: mov r14, r11
    r14 = v6103;

    // 0x140bdd8a5: imul rcx, rax
    rcx = v5861;

    // 0x140bdd8c7: mov rsi, r12
    rsi = v5806;

    // 0x140bdd8ca: xor rsi, rdx
    rsi = v6207;

    // 0x140bdd8d1: mov rcx, rsi
    rcx = v6218;

    // 0x140bdd8d8: mov r8, rsi
    r8 = v6218;

    // 0x140bdd90c: mov r13, rbx
    r13 = v5078;

    // 0x140bdd919: sub r8, r14
    r8 = v6305;

    // 0x140bdd946: or rdi, r15
    rdi = v5873;

    // 0x140bdd949: mov rbx, r15
    rbx = v5873;

    // 0x140bdd956: xor rbx, rdx
    rbx = v6374;

    // 0x140bdd95d: mov rcx, rbx
    rcx = v6383;

    // 0x140bdd964: mov rsi, rbx
    rsi = v6383;

    // 0x140bdd971: mov r15, qword ptr [rbp - 0x10]
    r15 = v6077;

    // 0x140bdd98d: mov rax, qword ptr [rbp - 0xa8]
    rax = v3133;

    // 0x140bdd994: add rax, r14
    rax = v6463;

    // 0x140bdd99b: add r14, r8
    r14 = v6323;

    // 0x140bdd99e: mov rax, rsi
    rax = v6445;

    // 0x140bdd9a1: sub rax, r14
    rax = v6492;

    // 0x140bdd9bb: mov rax, rdi
    rax = v6365;

    // 0x140bdd9be: xor rax, r10
    rax = v6512;

    // 0x140bdd9c5: mov rcx, rax
    rcx = v6523;

    // 0x140bdd9cc: mov r9, rax
    r9 = v6523;

    // 0x140bdd9e3: mov r11, rdi
    r11 = v6365;

    // 0x140bdd9e6: xor r11, rax
    r11 = v6559;

    // 0x140bdd9ed: mov rcx, r11
    rcx = v6570;

    // 0x140bdd9f4: mov rsi, r11
    rsi = v6570;

    // 0x140bdda2b: mov r9, rdi
    r9 = v6365;

    // 0x140bdda2e: xor r9, rax
    r9 = v6639;

    // 0x140bdda35: mov rcx, r9
    rcx = v6650;

    // 0x140bdda3c: mov r10, r9
    r10 = v6650;

    // 0x140bdda6b: mov r10, rdi
    r10 = v6365;

    // 0x140bdda6e: xor r10, rax
    r10 = v6711;

    // 0x140bdda75: mov rcx, r10
    rcx = v6722;

    // 0x140bdda7c: mov r11, r10
    r11 = v6722;

    // 0x140bddaae: mov rax, r12
    rax = v5806;

    // 0x140bddab1: xor rax, r11
    rax = v6788;

    // 0x140bddab8: mov rcx, rax
    rcx = v6799;

    // 0x140bddabf: mov r10, rax
    r10 = v6799;

    // 0x140bddad6: mov rdx, r12
    rdx = v5806;

    // 0x140bddad9: xor rdx, r15
    rdx = v6835;

    // 0x140bddae0: mov rcx, rdx
    rcx = v6846;

    // 0x140bddae7: mov rax, rdx
    rax = v6846;

    // 0x140bddb09: mov r11, r12
    r11 = v5806;

    // 0x140bddb0c: xor r11, rdx
    r11 = v6897;

    // 0x140bddb13: mov rcx, r11
    rcx = v6908;

    // 0x140bddb1a: mov r15, r11
    r15 = v6908;

    // 0x140bddb55: mov r11, r12
    r11 = v5806;

    // 0x140bddb58: xor r11, rdx
    r11 = v6980;

    // 0x140bddb5f: mov rcx, r11
    rcx = v6991;

    // 0x140bddb66: mov r15, r11
    r15 = v6991;

    // 0x140bddb99: mov rdx, r9
    rdx = v6786;

    // 0x140bddbac: xor rdi, rax
    rdi = v7099;

    // 0x140bddbb3: mov rcx, rdi
    rcx = v7108;

    // 0x140bddbba: mov r9, rdi
    r9 = v7108;

    // 0x140bddbce: add r14, rbx
    r14 = v6614;

    // 0x140bddbd1: mov rax, r9
    rax = v7148;

    // 0x140bddbd4: sub rax, r14
    rax = v7163;

    // 0x140bddbec: add r14, rcx
    r14 = v7190;

    // 0x140bddbf9: sub rdx, r14
    rdx = v7202;

    // 0x140bddbfc: add r8, qword ptr [rbp - 0x20]
    r8 = v6465;

    // 0x140bddc00: add r8, rbx
    r8 = v7212;

    // 0x140bddc03: add r8, rcx
    r8 = v7220;

    // 0x140bddc1b: mov r12, rcx
    r12 = v7246;

    // 0x140bddc1e: add rax, rdx
    rax = v7238;

    // 0x140bddc21: mov r13, rax
    r13 = v7254;

    // 0x140bddc28: mov rax, qword ptr [rbp - 0x130]
    rax = v3831;

    // 0x140bddc2f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4029;

    // 0x140bddc4a: mov r15, qword ptr [rbp - 0x148]
    r15 = v3764;

    // 0x140bddc65: mov rax, qword ptr [rbp - 0x128]
    rax = v4117;

    // 0x140bddc88: mov rax, qword ptr [rbp - 0x88]
    rax = v3427;

    // 0x140bddc8f: mov r10, rax
    r10 = v7374;

    // 0x140bddc92: xor r10, r8
    r10 = v7372;

    // 0x140bddc99: mov rcx, r10
    rcx = v7385;

    // 0x140bddca0: mov rdi, r10
    rdi = v7385;

    // 0x140bddcb4: mov rbx, rax
    rbx = v7374;

    // 0x140bddcb7: xor rbx, r11
    rbx = v7414;

    // 0x140bddcbe: mov rcx, rbx
    rcx = v7425;

    // 0x140bddcc5: mov r14, rbx
    r14 = v7425;

    // 0x140bddccc: shr r14, cl
    r14 = v7440;

    // 0x140bddcf7: mov r11, rax
    r11 = v7374;

    // 0x140bddcfa: xor r11, r10
    r11 = v7492;

    // 0x140bddd01: mov rcx, r11
    rcx = v7503;

    // 0x140bddd08: mov rbx, r11
    rbx = v7503;

    // 0x140bddd36: xor rax, r8
    rax = v7566;

    // 0x140bddd3d: mov rcx, rax
    rcx = v7575;

    // 0x140bddd44: mov r11, rax
    r11 = v7575;

    // 0x140bddd6b: and cl, byte ptr [rbp - 0x28]
    rcx = t87;

    // 0x140bddd6e: mov rax, qword ptr [rbp - 0xd8]
    rax = v4987;

    // 0x140bddd89: movzx ecx, cl
    rcx = t88;

    // 0x140bddd8c: and ecx, edi
    rcx = t89;

    // 0x140bddd8e: imul r15, rcx
    r15 = t90;

    // 0x140bddd92: add r15, rdx
    r15 = t91;

    // 0x140bddd95: mov rax, qword ptr [rbp - 0x40]
    rax = v3150;

    // 0x140bddd99: mov rdx, rax
    rdx = v7696;

    // 0x140bddd9c: mov r10, qword ptr [rbp - 0x38]
    r10 = v6285;

    // 0x140bddda0: or rdx, r10
    rdx = v7698;

    // 0x140bddda3: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3255;

    // 0x140bdddaa: sub rsi, r15
    rsi = t92;

    // 0x140bdddad: imul rdx, rsi
    rdx = v7711;

    // 0x140bdddbb: imul rdi, qword ptr [rbp - 0xa0]
    rdi = t93;

    // 0x140bdddc3: sub rdi, r15
    rdi = t94;

    // 0x140bdddc6: sub rdi, rdx
    rdi = t95;

    // 0x140bdddc9: sub rsi, rdx
    rsi = t96;

    // 0x140bdddcc: add rdx, r15
    rdx = t97;

    // 0x140bdddcf: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6416;

    // 0x140bdddd7: sub rsi, rdi
    rsi = v7745;

    // 0x140bdddda: add rdx, rdi
    rdx = v7753;

    // 0x140bddddd: mov r14, qword ptr [rbp - 0x18]
    r14 = v7081;

    // 0x140bddde1: mov rdi, r14
    rdi = v7783;

    // 0x140bddde4: mov r15, r12
    r15 = v7252;

    // 0x140bddde7: or rdi, r12
    rdi = v7252;

    // 0x140bdddf2: add rdx, rsi
    rdx = v7775;

    // 0x140bdddf5: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x140bdde28: or r8, rdx
    r8 = v7845;

    // 0x140bdde2b: add r8, qword ptr [rbp - 0x30]
    r8 = v4620;

    // 0x140bdde2f: mov rdx, r10
    rdx = v7700;

    // 0x140bdde32: mov r11, r10
    r11 = v7700;

    // 0x140bdde35: or r11, r15
    r11 = v7787;

    // 0x140bdde3c: mov r10, r14
    r10 = v7783;

    // 0x140bdde3f: or r10, rbx
    r10 = v7761;

    // 0x140bdde42: or r11, r10
    r11 = v7911;

    // 0x140bdde45: mov r13, r11
    r13 = v7918;

    // 0x140bdde48: or r13, rax
    r13 = v7696;

    // 0x140bdde4b: mov rax, qword ptr [rbp - 0x178]
    rax = v3280;

    // 0x140bdde52: sub rax, r8
    rax = v7934;

    // 0x140bdde55: imul rax, r13
    rax = v7936;

    // 0x140bdde59: add rax, r8
    rax = v7944;

    // 0x140bdde61: mov rax, qword ptr [rbp - 0x180]
    rax = v3293;

    // 0x140bdde68: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5523;

    // 0x140bdde6f: sub rax, rsi
    rax = v7967;

    // 0x140bdde76: add rax, rsi
    rax = v7969;

    // 0x140bdde88: mov rbx, qword ptr [rbp - 0x188]
    rbx = v3306;

    // 0x140bdde8f: imul r8, rbx
    r8 = t98;

    // 0x140bdde93: mov rax, qword ptr [rbp - 0xc8]
    rax = v5651;

    // 0x140bdde9a: sub rbx, rax
    rbx = v8004;

    // 0x140bdde9d: or r10, rdx
    r10 = v7887;

    // 0x140bddea4: sub r8, rax
    r8 = v8006;

    // 0x140bddea7: sub r8, rbx
    r8 = v8031;

    // 0x140bddeae: add r8, rbx
    r8 = v8027;

    // 0x140bddeb1: add r8, rax
    r8 = v8010;

    // 0x140bddeb9: mov rax, qword ptr [rbp - 0x90]
    rax = v3319;

    // 0x140bddec0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5459;

    // 0x140bddec7: sub rax, rdx
    rax = v8078;

    // 0x140bddece: add rax, rdx
    rax = v8080;

    // 0x140bdded1: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5025;

    // 0x140bddedb: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4790;

    // 0x140bddee2: lea ebx, [rsi + rdx]
    rbx = t80;

    // 0x140bddee5: and dl, sil
    rdx = t99;

    // 0x140bddee8: mov r8d, ebx
    r8 = t80;

    // 0x140bddeeb: sub r8b, dl
    r8 = t100;

    // 0x140bddef1: seta r14b
    r14 = t101;

    // 0x140bddf00: sbb r14b, 0
    r14 = t101;

    // 0x140bddf04: shl r14b, 5
    r14 = t102;

    // 0x140bddf08: and r8b, 0x1f
    r8 = t103;

    // 0x140bddf0c: or r8b, r14b
    r8 = t104;

    // 0x140bddf0f: mov rax, qword ptr [rbp - 0x190]
    rax = v3334;

    // 0x140bddf16: mov rbx, rax
    rbx = v8190;

    // 0x140bddf19: and rbx, 0xffffffffffffff00
    rbx = t105;

    // 0x140bddf20: movzx r8d, r8b
    r8 = t106;

    // 0x140bddf24: or r8, rbx
    r8 = t107;

    // 0x140bddf27: sub rax, r8
    rax = t108;

    // 0x140bddf2a: imul rax, r13
    rax = v8212;

    // 0x140bddf2e: add rax, r8
    rax = t109;

    // 0x140bddf39: mov rsi, qword ptr [rbp - 0x118]
    rsi = v5084;

    // 0x140bddf40: mov r8, qword ptr [rbp - 0x100]
    r8 = v5164;

    // 0x140bddf65: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2794;

    // 0x140bddf69: mov r14, rdi
    r14 = v8271;

    // 0x140bddf6c: xor r14, rbx
    r14 = v8269;

    // 0x140bddf73: mov rcx, r14
    rcx = v8282;

    // 0x140bddf7a: mov r15, r14
    r15 = v8282;

    // 0x140bddf91: mov rdx, rdi
    rdx = v8271;

    // 0x140bddf94: xor rdx, r14
    rdx = v8318;

    // 0x140bddf9b: mov rcx, rdx
    rcx = v8329;

    // 0x140bddfa2: mov rax, rdx
    rax = v8329;

    // 0x140bddfc7: add r8, rsi
    r8 = v8245;

    // 0x140bddff1: add r8, rcx
    r8 = v8389;

    // 0x140bddff4: mov rdx, rdi
    rdx = v8271;

    // 0x140bde00a: mov rax, rdx
    rax = v8453;

    // 0x140bde00d: mov r14, qword ptr [rbp - 0x38]
    r14 = v6285;

    // 0x140bde015: sub rbx, rax
    rbx = v8443;

    // 0x140bde01b: mov r8, qword ptr [rbp - 0x10]
    r8 = v6416;

    // 0x140bde023: sub rdx, rax
    rdx = v8453;

    // 0x140bde026: sub rdx, rbx
    rdx = v8491;

    // 0x140bde02e: add rsi, qword ptr [rbp - 0x150]
    rsi = v5184;

    // 0x140bde035: add rsi, rcx
    rsi = v8415;

    // 0x140bde038: add rsi, rax
    rsi = v8465;

    // 0x140bde03b: add rsi, rbx
    rsi = v8487;

    // 0x140bde03e: add rsi, rdx
    rsi = v8507;

    // 0x140bde053: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3347;

    // 0x140bde05a: imul rax, rcx
    rax = t110;

    // 0x140bde05e: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5587;

    // 0x140bde065: sub rcx, rdx
    rcx = v8564;

    // 0x140bde06c: sub rax, rdx
    rax = v8566;

    // 0x140bde06f: add rdx, rcx
    rdx = v8580;

    // 0x140bde072: sub rax, rcx
    rax = v8584;

    // 0x140bde075: mov r10, qword ptr [rbp - 0x48]
    r10 = v7787;

    // 0x140bde07d: add rax, rdx
    rax = v8592;

    // 0x140bde092: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3360;

    // 0x140bde099: imul rax, rcx
    rax = t111;

    // 0x140bde0a1: add rax, rcx
    rax = v8635;

    // 0x140bde0ac: mov rax, qword ptr [rbp - 0xa0]
    rax = v3373;

    // 0x140bde0b3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5331;

    // 0x140bde0b7: sub rax, rcx
    rax = v8664;

    // 0x140bde0be: add rax, rcx
    rax = v8666;

    // 0x140bde0c9: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3386;

    // 0x140bde0d0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5267;

    // 0x140bde0d4: sub rax, rcx
    rax = v8699;

    // 0x140bde0db: add rax, rcx
    rax = v8701;

    // 0x140bde0e6: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3399;

    // 0x140bde0ed: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5395;

    // 0x140bde0f4: sub rax, rcx
    rax = v8734;

    // 0x140bde0fb: add rax, rcx
    rax = v8736;

    // 0x140bde110: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2796;

    // 0x140bde117: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3412;

    // 0x140bde11e: sub rdx, rax
    rdx = t112;

    // 0x140bde12b: add rcx, rdx
    rcx = t113;

    // 0x140bde12e: imul rcx, r13
    rcx = v8792;

    // 0x140bde13f: add rdx, rcx
    rdx = t114;

    // 0x140bde14a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3133;

    // 0x140bde151: mov rax, rdx
    rax = v8833;

    // 0x140bde154: mov rsi, qword ptr [rbp - 0x120]
    rsi = v5713;

    // 0x140bde15b: sub rax, rsi
    rax = v8835;

    // 0x140bde16f: add rsi, rcx
    rsi = v8857;

    // 0x140bde172: sub rax, rcx
    rax = v8839;

    // 0x140bde18c: mov r9, r8
    r9 = v8485;

    // 0x140bde193: add rsi, rcx
    rsi = v8905;

    // 0x140bde196: sub rax, rcx
    rax = v8895;

    // 0x140bde1a6: mov r8, qword ptr [rbp - 0x18]
    r8 = v7081;

    // 0x140bde1ae: add rcx, rsi
    rcx = v8909;

    // 0x140bde1bb: sub rax, rcx
    rax = v8949;

    // 0x140bde1c2: add rax, rcx
    rax = v8941;

    // 0x140bde1fb: add rdx, rcx
    rdx = v9011;

    // 0x140bde210: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v2792;

    // 0x140bde226: mov rsi, r14
    rsi = v8463;

    // 0x140bde229: mov rcx, r14
    rcx = v8463;

    // 0x140bde244: add rax, rsi
    rax = v9083;

    // 0x140bde259: sub rsi, rax
    rsi = v9079;

    // 0x140bde25c: add rdx, rsi
    rdx = v9097;

    // 0x140bde263: sub rsi, rdx
    rsi = v9103;

    // 0x140bde266: mov r8, rsi
    r8 = v9123;

    // 0x140bde273: add rsi, r8
    rsi = v9133;

    // 0x140bde27a: add rcx, rdi
    rcx = v9044;

    // 0x140bde27d: add rcx, rax
    rcx = v9147;

    // 0x140bde280: add rcx, rdx
    rcx = v9155;

    // 0x140bde283: add rcx, rsi
    rcx = v9163;

    // 0x140bde29e: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v9023;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v9054;

    // 0x14038d65a: mov rsp, r12
    rsp = v7819;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t115;
    zmm0 = t116;
    zmm0 = t117;
    zmm0 = t118;
    zmm0 = t119;

    // 0x14038d691: mov r12, rsp
    r12 = v10012;

    // 0x1410853d7: mov rbp, rsp
    rbp = v10104;

    // 0x1410853e1: mov rax, qword ptr [r12]
    rax = v10044;

    // 0x1410853ec: mov rax, qword ptr [r12 + 8]
    rax = v7811;

    // 0x141085400: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v10065;

    // 0x14108541f: mov rax, r10
    rax = v10167;

    // 0x141085445: mov r8, rdi
    r8 = v10212;

    // 0x14108545f: mov r13, rdi
    r13 = v10244;

    // 0x141085473: mov rdi, rsi
    rdi = v10154;

    // 0x141085487: or r11, r8
    r11 = v10273;

    // 0x14108548a: imul rdx, r11
    rdx = v10187;

    // 0x141085494: mov eax, dword ptr [r12 + 0x30]
    rax = t120;

    // 0x1410854ea: mov rsi, qword ptr [r12 + 0x100]
    rsi = v8645;

    // 0x141085526: mov rdx, qword ptr [r12 + 0x170]
    rdx = v8814;

    // 0x14108555f: mov rdx, r10
    rdx = v10167;

    // 0x141085572: imul rsi, r11
    rsi = v10506;

    // 0x141085597: mov rdx, r10
    rdx = v10167;

    // 0x1410855aa: imul rsi, r11
    rsi = v10568;

    // 0x1410855cf: mov rdx, r10
    rdx = v10167;

    // 0x1410855e2: imul rsi, r11
    rsi = v10630;

    // 0x141085607: mov rcx, r10
    rcx = v10167;

    // 0x14108561a: imul rdx, r11
    rdx = v10692;

    // 0x14108563f: mov rax, r10
    rax = v10167;

    // 0x141085652: imul rcx, r11
    rcx = v10754;

    // 0x141085674: mov rax, r10
    rax = v10167;

    // 0x141085687: imul rcx, r11
    rcx = v10825;

    // 0x1410856a5: mov rax, r10
    rax = v10167;

    // 0x1410856b8: imul rcx, r11
    rcx = v10885;

    // 0x1410856bc: mov rbx, r11
    rbx = v10286;

    // 0x1410856e7: mov r11, rcx
    r11 = v10948;

    // 0x141085770: add r8, rcx
    r8 = v11048;

    // 0x141085773: mov rsi, r9
    rsi = v10152;

    // 0x14108577f: imul r10, rbx
    r10 = v11136;

    // 0x14108578c: add r8, rdx
    r8 = v11110;

    // 0x1410857bb: sub rsi, rcx
    rsi = v11221;

    // 0x1410857be: sub rsi, rdx
    rsi = v11229;

    // 0x1410857ce: mov rcx, rax
    rcx = v11247;

    // 0x1410857d6: mov r13, qword ptr [rbp - 0x10]
    r13 = v10368;

    // 0x1410857da: mov r10, r13
    r10 = v11259;

    // 0x1410857f6: mov r11, rdi
    r11 = v11299;

    // 0x141085808: add r11, rax
    r11 = v11312;

    // 0x141085812: mov rax, rsi
    rax = v11335;

    // 0x141085819: add rax, r11
    rax = v11327;

    // 0x14108582d: mov r14, rax
    r14 = v11348;

    // 0x141085860: mov r9, r14
    r9 = v11378;

    // 0x14108588a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v10433;

    // 0x141085891: mov r12, qword ptr [rbp - 0x78]
    r12 = v10774;

    // 0x1410858c1: mov r10, qword ptr [rbp - 0x10]
    r10 = v10368;

    // 0x1410858ec: mov rdi, qword ptr [rbp - 0x18]
    rdi = v11358;

    // 0x141085930: mov r9, qword ptr [rbp - 0xc8]
    r9 = v10407;

    // 0x141085937: mov r10, qword ptr [rbp - 0x88]
    r10 = v10845;

    // 0x14108597a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10948;

    // 0x14108599a: add rax, rcx
    rax = v11868;

    // 0x1410859a6: sub rax, r14
    rax = v11889;

    // 0x1410859ae: mov r12, qword ptr [rbp - 0x50]
    r12 = v10990;

    // 0x1410859b2: add r14, r12
    r14 = v11915;

    // 0x1410859b5: add r14, rax
    r14 = v11917;

    // 0x1410859da: mov r10, qword ptr [rbp - 0xb0]
    r10 = v10355;

    // 0x1410859e1: mov rax, r10
    rax = v11954;

    // 0x1410859f5: mov r11, rcx
    r11 = v11947;

    // 0x1410859ff: imul r15, qword ptr [rbp - 0x68]
    r15 = v12009;

    // 0x141085a0e: mov r13, qword ptr [rbp - 0xa0]
    r13 = v10433;

    // 0x141085a15: mov rsi, r13
    rsi = v12023;

    // 0x141085a18: xor rsi, rdx
    rsi = v12021;

    // 0x141085a1f: mov rcx, rsi
    rcx = v12034;

    // 0x141085a26: mov rax, rsi
    rax = v12034;

    // 0x141085a2d: shr rax, cl
    rax = v12049;

    // 0x141085a3a: mov r8, r13
    r8 = v12023;

    // 0x141085a3d: xor r8, rdi
    r8 = v12063;

    // 0x141085a44: mov rcx, r8
    rcx = v12074;

    // 0x141085a4b: mov r9, r8
    r9 = v12074;

    // 0x141085a52: shr r9, cl
    r9 = v12089;

    // 0x141085a7d: mov rsi, r13
    rsi = v12023;

    // 0x141085a80: xor rsi, rdx
    rsi = v12142;

    // 0x141085a87: mov rcx, rsi
    rcx = v12153;

    // 0x141085a8e: mov r8, rsi
    r8 = v12153;

    // 0x141085ab9: mov r8, r13
    r8 = v12023;

    // 0x141085abc: xor r8, rdx
    r8 = v12209;

    // 0x141085ac3: mov rcx, r8
    rcx = v12220;

    // 0x141085aca: mov r9, r8
    r9 = v12220;

    // 0x141085afb: mov rbx, rdx
    rbx = v12286;

    // 0x141085b14: mov r8, r13
    r8 = v12023;

    // 0x141085b17: xor r8, rsi
    r8 = v12323;

    // 0x141085b1e: mov rcx, r8
    rcx = v12334;

    // 0x141085b25: mov r9, r8
    r9 = v12334;

    // 0x141085b39: mov r10, qword ptr [rbp - 0xd0]
    r10 = v10420;

    // 0x141085b40: mov r11, qword ptr [rbp - 0x38]
    r11 = v10918;

    // 0x141085b70: mov r9, qword ptr [rbp - 0xa8]
    r9 = v10446;

    // 0x141085b77: mov r8, r9
    r8 = v12419;

    // 0x141085b7a: xor r8, rax
    r8 = t121;

    // 0x141085b7d: imul r8, rax
    r8 = t122;

    // 0x141085b81: mov rcx, r8
    rcx = v12430;

    // 0x141085b84: shr rcx, 0x3c
    rcx = t123;

    // 0x141085b88: mov rsi, r8
    rsi = v12430;

    // 0x141085b8b: shr rsi, 0x20
    rsi = t124;

    // 0x141085b8f: shr rsi, cl
    rsi = t125;

    // 0x141085b99: xor rsi, r8
    rsi = t126;

    // 0x141085b9c: imul rsi, rax
    rsi = t127;

    // 0x141085baa: mov rdi, r9
    rdi = v12419;

    // 0x141085bad: xor rdi, rdx
    rdi = t128;

    // 0x141085bb0: imul rdi, rdx
    rdi = t129;

    // 0x141085bb4: mov rcx, rdi
    rcx = v12492;

    // 0x141085bb7: shr rcx, 0x3c
    rcx = t130;

    // 0x141085bbb: mov rax, rdi
    rax = v12492;

    // 0x141085bbe: shr rax, 0x20
    rax = t131;

    // 0x141085bc2: shr rax, cl
    rax = t132;

    // 0x141085bc5: xor rax, rdi
    rax = t133;

    // 0x141085bc8: imul rax, rdx
    rax = t134;

    // 0x141085bcc: xor rsi, rax
    rsi = t135;

    // 0x141085bd9: mov rdi, r9
    rdi = v12419;

    // 0x141085bdc: xor rdi, rdx
    rdi = t136;

    // 0x141085bdf: imul rdi, rdx
    rdi = t137;

    // 0x141085be3: mov rcx, rdi
    rcx = v12550;

    // 0x141085be6: shr rcx, 0x3c
    rcx = t138;

    // 0x141085bea: mov r8, rdi
    r8 = v12550;

    // 0x141085bed: shr r8, 0x20
    r8 = t139;

    // 0x141085bf1: shr r8, cl
    r8 = t140;

    // 0x141085bfe: xor rcx, rsi
    rcx = t141;

    // 0x141085c01: mov r10, rcx
    r10 = v12581;

    // 0x141085c08: xor r8, rdi
    r8 = t142;

    // 0x141085c0b: imul r8, rdx
    r8 = t143;

    // 0x141085c0f: xor r8, rax
    r8 = t144;

    // 0x141085c1e: xor rdx, r8
    rdx = t145;

    // 0x141085c21: sete cl
    rcx = t146;

    // 0x141085c32: mov rdi, r9
    rdi = v12419;

    // 0x141085c35: xor rdi, rsi
    rdi = t147;

    // 0x141085c38: imul rdi, rsi
    rdi = t148;

    // 0x141085c3c: mov rcx, rdi
    rcx = v12659;

    // 0x141085c3f: shr rcx, 0x3c
    rcx = t149;

    // 0x141085c43: mov r8, rdi
    r8 = v12659;

    // 0x141085c46: shr r8, 0x20
    r8 = t150;

    // 0x141085c4a: shr r8, cl
    r8 = t151;

    // 0x141085c4d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11020;

    // 0x141085c51: mov r9, qword ptr [rbp - 0x40]
    r9 = v11144;

    // 0x141085c59: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11163;

    // 0x141085c5d: mov r9, qword ptr [rbp - 0x58]
    r9 = v11284;

    // 0x141085c65: xor r8, rdi
    r8 = t152;

    // 0x141085c68: imul r8, rsi
    r8 = t153;

    // 0x141085c6c: xor r8, rax
    r8 = t154;

    // 0x141085c79: xor rax, r8
    rax = t155;

    // 0x141085c83: or rdx, r10
    rdx = t156;

    // 0x141085c89: or rdx, rax
    rdx = t157;

    // 0x141085c8c: mov rax, qword ptr [r15 + rbx]
    rax = v11925;

    // 0x141085c90: setne r9b
    r9 = t158;

    // 0x141085c9e: mov rdi, rax
    rdi = v12777;

    // 0x141085ca8: mov rcx, rdi
    rcx = v12792;

    // 0x141085caf: mov rdx, rdi
    rdx = v12792;

    // 0x141085cb6: shr rdx, cl
    rdx = v12807;

    // 0x141085cc3: mov r10, rax
    r10 = v12777;

    // 0x141085cc6: mov r14, rax
    r14 = v12777;

    // 0x141085cd0: mov rcx, r10
    rcx = v12834;

    // 0x141085cd7: mov rax, r10
    rax = v12834;

    // 0x141085d09: mov rdi, r14
    rdi = v12825;

    // 0x141085d13: mov rcx, rdi
    rcx = v12912;

    // 0x141085d1a: mov r8, rdi
    r8 = v12912;

    // 0x141085d3b: mov r10, qword ptr [rbp - 0x28]
    r10 = v10244;

    // 0x141085d50: sub rdx, r11
    rdx = v12988;

    // 0x141085d79: mov rdi, r14
    rdi = v12825;

    // 0x141085d83: mov rcx, rdi
    rcx = v13052;

    // 0x141085d8a: mov r8, rdi
    r8 = v13052;

    // 0x141085d9b: mov rcx, r10
    rcx = v12968;

    // 0x141085dc2: mov r10, rsi
    r10 = v13134;

    // 0x141085dd3: mov rdi, r14
    rdi = v12825;

    // 0x141085ddd: mov rcx, rdi
    rcx = v13165;

    // 0x141085de4: mov r8, rdi
    r8 = v13165;

    // 0x141085dfc: add rdx, r11
    rdx = v12466;

    // 0x141085dff: mov rax, r8
    rax = v13205;

    // 0x141085e02: sub rax, rdx
    rax = v13231;

    // 0x141085e1c: mov r9, qword ptr [rbp - 0x10]
    r9 = v10368;

    // 0x141085e20: mov rdi, r9
    rdi = v13253;

    // 0x141085e23: xor rdi, rsi
    rdi = v13251;

    // 0x141085e2a: mov rcx, rdi
    rcx = v13264;

    // 0x141085e31: mov rax, rdi
    rax = v13264;

    // 0x141085e3f: add r8, rdx
    r8 = v13223;

    // 0x141085e53: mov rdi, r9
    rdi = v13253;

    // 0x141085e56: xor rdi, rdx
    rdi = v13316;

    // 0x141085e5d: mov rcx, rdi
    rcx = v13327;

    // 0x141085e64: mov rsi, rdi
    rsi = v13327;

    // 0x141085e82: mov rdi, r9
    rdi = v13253;

    // 0x141085e85: xor rdi, rdx
    rdi = v13374;

    // 0x141085e8c: mov rcx, rdi
    rcx = v13385;

    // 0x141085e93: mov r10, rdi
    r10 = v13385;

    // 0x141085ece: mov rdx, r9
    rdx = v13253;

    // 0x141085ed1: mov r11, r9
    r11 = v13253;

    // 0x141085ed4: xor rdx, rax
    rdx = v13457;

    // 0x141085edb: mov rcx, rdx
    rcx = v13470;

    // 0x141085ee2: mov r10, rdx
    r10 = v13470;

    // 0x141085f03: mov r14, qword ptr [rbp - 0x48]
    r14 = v10269;

    // 0x141085f0a: mov r9, qword ptr [rbp - 8]
    r9 = v10212;

    // 0x141085f22: sub rdx, r8
    rdx = v13550;

    // 0x141085f33: mov rax, r10
    rax = v13578;

    // 0x141085f40: xor r11, r10
    r11 = v13582;

    // 0x141085f47: mov rcx, r11
    rcx = v13591;

    // 0x141085f4e: mov rdi, r11
    rdi = v13591;

    // 0x141085f69: sub rdi, r8
    rdi = v13649;

    // 0x141085f6c: sub rdi, rdx
    rdi = v13656;

    // 0x141085f79: mov rbx, r13
    rbx = v12023;

    // 0x141085f7c: xor rbx, r10
    rbx = v13672;

    // 0x141085f83: mov rcx, rbx
    rcx = v13683;

    // 0x141085f8a: mov r11, rbx
    r11 = v13683;

    // 0x141085fb2: mov rbx, r13
    rbx = v12023;

    // 0x141085fb5: xor rbx, rdi
    rbx = v13733;

    // 0x141085fbc: mov rcx, rbx
    rcx = v13744;

    // 0x141085fc3: mov r10, rbx
    r10 = v13744;

    // 0x141085fee: mov rbx, r13
    rbx = v12023;

    // 0x141085ff1: xor rbx, r11
    rbx = v13800;

    // 0x141085ff8: mov rcx, rbx
    rcx = v13811;

    // 0x141085fff: mov r15, rbx
    r15 = v13811;

    // 0x141086006: shr r15, cl
    r15 = v13826;

    // 0x141086027: mov r9, r14
    r9 = v13526;

    // 0x14108602a: mov r14, qword ptr [rbp - 0x20]
    r14 = v11199;

    // 0x141086035: add r11, r8
    r11 = v13297;

    // 0x141086042: sub rbx, r11
    rbx = v13894;

    // 0x141086062: mov r12, r13
    r12 = v12023;

    // 0x141086065: mov rax, r13
    rax = v12023;

    // 0x141086068: xor r12, r15
    r12 = v13930;

    // 0x14108606f: mov rcx, r12
    rcx = v13943;

    // 0x141086076: mov r13, r12
    r13 = v13943;

    // 0x1410860ab: mov rdi, r14
    rdi = v14013;

    // 0x1410860b8: mov r14, rax
    r14 = v13934;

    // 0x1410860bb: mov r12, rax
    r12 = v13934;

    // 0x1410860be: xor r12, r15
    r12 = v14022;

    // 0x1410860c5: mov rcx, r12
    rcx = v14035;

    // 0x1410860cc: mov rax, r12
    rax = v14035;

    // 0x1410860e7: mov rcx, rax
    rcx = v14075;

    // 0x1410860ea: sub rcx, r8
    rcx = v14093;

    // 0x1410860ed: sub rcx, rdx
    rcx = v14095;

    // 0x1410860f0: sub rcx, rsi
    rcx = v14103;

    // 0x1410860f3: sub rcx, rbx
    rcx = v14111;

    // 0x141086103: add r11, qword ptr [rbp - 0xe0]
    r11 = v10126;

    // 0x14108610a: add r11, rbx
    r11 = v14137;

    // 0x14108611e: mov r15, rdi
    r15 = v14020;

    // 0x141086128: add rax, rdx
    rax = v14155;

    // 0x14108613c: mov r12, r9
    r12 = v13873;

    // 0x141086142: mov rdi, qword ptr [rbp - 0x98]
    rdi = v10139;

    // 0x141086149: mov rcx, rdi
    rcx = v14210;

    // 0x14108614c: sub rcx, rdx
    rcx = t159;

    // 0x141086159: add rcx, rsi
    rcx = t160;

    // 0x14108615e: mov r8, qword ptr [rbp - 0x118]
    r8 = v12738;

    // 0x141086165: or r8, qword ptr [rbp - 0x18]
    r8 = t161;

    // 0x141086169: sete bl
    rbx = t162;

    // 0x14108616c: mov rax, qword ptr [rbp - 0x38]
    rax = v12635;

    // 0x141086170: and eax, ebx
    rax = t163;

    // 0x141086172: mov r9, qword ptr [rbp - 8]
    r9 = v13620;

    // 0x141086176: or r9, qword ptr [rbp - 0xf0]
    r9 = v13532;

    // 0x14108617d: or rax, qword ptr [rbp - 0xd8]
    rax = t164;

    // 0x141086188: mov r10, qword ptr [rbp - 0x28]
    r10 = v13134;

    // 0x14108618c: mov rbx, r10
    rbx = v14287;

    // 0x14108618f: or rbx, rax
    rbx = v14269;

    // 0x141086192: mov rax, rbx
    rax = v14291;

    // 0x141086195: imul rax, rcx
    rax = t165;

    // 0x14108619c: sub r8, rax
    r8 = t166;

    // 0x14108619f: sub r8, rdx
    r8 = t167;

    // 0x1410861a2: add r8, rsi
    r8 = t168;

    // 0x1410861a9: sub rcx, r8
    rcx = v14224;

    // 0x1410861ac: sub rcx, rax
    rcx = t169;

    // 0x1410861af: add rax, rdx
    rax = t170;

    // 0x1410861b2: add rax, r8
    rax = v14350;

    // 0x1410861bf: add rdx, rax
    rdx = t171;

    // 0x1410861c2: or r15, qword ptr [rbp - 0x40]
    r15 = v13904;

    // 0x1410861ca: add rdx, rcx
    rdx = v14368;

    // 0x1410861db: mov rax, qword ptr [rbp - 0x90]
    rax = v10329;

    // 0x1410861ea: add rcx, rax
    rcx = v14408;

    // 0x1410861f4: mov ecx, edi
    rcx = t172;

    // 0x141086200: imul rsi, rcx
    rsi = t173;

    // 0x141086204: mov rax, qword ptr [rbp - 0x120]
    rax = v10342;

    // 0x14108620b: sub rcx, rax
    rcx = v14438;

    // 0x14108620e: mov r8, qword ptr [rbp - 0x30]
    r8 = v12970;

    // 0x141086216: sub rsi, rax
    rsi = v14442;

    // 0x141086219: sub rsi, rcx
    rsi = v14462;

    // 0x141086220: add rsi, rcx
    rsi = v14458;

    // 0x141086223: add rax, rsi
    rax = v14482;

    // 0x141086226: mov rcx, r9
    rcx = v14262;

    // 0x141086229: or rcx, r15
    rcx = v14376;

    // 0x141086237: add rsi, rax
    rsi = v14490;

    // 0x141086251: mov r13, qword ptr [rbp - 0x110]
    r13 = v12825;

    // 0x141086258: mov rdx, r13
    rdx = v14549;

    // 0x141086262: mov rcx, rdx
    rcx = v14560;

    // 0x141086269: mov rax, rdx
    rax = v14560;

    // 0x141086298: mov rcx, r13
    rcx = v14619;

    // 0x14108629f: mov r10, r13
    r10 = v14619;

    // 0x1410862db: mov r11, qword ptr [rbp - 0xb8]
    r11 = v10152;

    // 0x1410862e2: mov rax, r11
    rax = v14691;

    // 0x1410862ef: mov rcx, r13
    rcx = v14677;

    // 0x1410862fc: mov r14, r11
    r14 = v14691;

    // 0x141086322: lea rax, [r12 + r11]
    rax = v14691;

    // 0x141086329: mov r8, qword ptr [rbp - 0x28]
    r8 = v13134;

    // 0x141086331: add rax, rcx
    rax = v14783;

    // 0x141086334: add rcx, r12
    rcx = v14685;

    // 0x14108633f: add rcx, rax
    rcx = v14799;

    // 0x14108634c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10269;

    // 0x141086360: mov r13, qword ptr [rbp - 0x10]
    r13 = v10368;

    // 0x141086364: add r13, r12
    r13 = v14848;

    // 0x141086367: imul r13, rbx
    r13 = t174;

    // 0x14108636f: sub r12, r13
    r12 = t175;

    // 0x141086372: add r13, rax
    r13 = t176;

    // 0x141086375: mov rdx, r9
    rdx = v14262;

    // 0x14108638d: mov r9, rdi
    r9 = v14837;

    // 0x141086390: sub rax, r13
    rax = t177;

    // 0x141086393: mov rdi, r13
    rdi = v14886;

    // 0x141086396: sub rax, r12
    rax = v14922;

    // 0x1410863a3: add r13, rax
    r13 = t178;

    // 0x1410863a6: add rdi, r12
    rdi = v14930;

    // 0x1410863b3: add rbx, rdi
    rbx = t179;

    // 0x1410863ba: add rbx, r13
    rbx = v14960;

    // 0x1410863bd: mov rax, qword ptr [rbp - 0xc0]
    rax = v10381;

    // 0x1410863d6: add rdi, rax
    rdi = v14980;

    // 0x1410863e7: mov rax, qword ptr [rbp - 0x130]
    rax = v10394;

    // 0x1410863ee: imul r12, rax
    r12 = t180;

    // 0x1410863f2: mov rdi, qword ptr [rbp - 0x138]
    rdi = v10459;

    // 0x1410863f9: sub rax, rdi
    rax = v15013;

    // 0x1410863fc: mov r13, rdx
    r13 = v14894;

    // 0x1410863ff: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12970;

    // 0x141086403: or r13, rdx
    r13 = v15031;

    // 0x141086406: or r13, r8
    r13 = v14793;

    // 0x14108640d: sub r12, rdi
    r12 = v15015;

    // 0x141086410: sub r12, r13
    r12 = v15051;

    // 0x141086417: add r12, r13
    r12 = v15047;

    // 0x14108641a: add r12, rdi
    r12 = v15019;

    // 0x14108642a: mov r13, r11
    r13 = v14691;

    // 0x14108642d: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10407;

    // 0x141086434: sub r13, rdi
    r13 = v15096;

    // 0x141086475: add rdi, rax
    rdi = v15162;

    // 0x14108649b: sub rdx, rdi
    rdx = v15213;

    // 0x14108649e: mov r8, qword ptr [rbp - 0x28]
    r8 = v13134;

    // 0x1410864a6: add rdi, rdx
    rdi = v15227;

    // 0x1410864a9: add rdx, rax
    rdx = v15162;

    // 0x1410864af: mov r11, qword ptr [rbp - 0x20]
    r11 = v14500;

    // 0x1410864b7: add rdx, rdi
    rdx = v15231;

    // 0x1410864ba: mov r10, qword ptr [rbp - 0xd0]
    r10 = v10420;

    // 0x1410864c1: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10446;

    // 0x1410864c8: sub r10, rdi
    r10 = t181;

    // 0x1410864cb: mov rax, qword ptr [rbp - 0x50]
    rax = v13110;

    // 0x1410864d3: mov rax, qword ptr [rbp - 0x128]
    rax = v10021;

    // 0x1410864da: mov r13, qword ptr [rbp - 0xf8]
    r13 = v14180;

    // 0x1410864e4: mov r9, qword ptr [rbp - 0x18]
    r9 = v14387;

    // 0x1410864ec: mov r9, qword ptr [rbp - 0x90]
    r9 = v14418;

    // 0x14108650c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v14992;

    // 0x141086525: mov r12, rax
    r12 = v15290;

    // 0x14108652b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10273;

    // 0x141086537: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14269;

    // 0x14108653b: and ecx, eax
    rcx = t182;

    // 0x14108653d: or rcx, r11
    rcx = v15417;

    // 0x141086540: imul rcx, r10
    rcx = t183;

    // 0x141086544: add rcx, rdi
    rcx = t184;

    // 0x141086559: mov rcx, qword ptr [rbp - 0x140]
    rcx = v10314;

    // 0x141086560: imul rax, rcx
    rax = t185;

    // 0x141086564: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v10433;

    // 0x14108656b: sub rcx, rdx
    rcx = v15456;

    // 0x14108656e: mov r9, qword ptr [rbp - 0x30]
    r9 = v12970;

    // 0x141086576: sub rax, rdx
    rax = v15458;

    // 0x141086579: sub rax, rcx
    rax = v15478;

    // 0x14108657c: mov rdi, r8
    rdi = v15225;

    // 0x141086583: add rax, rcx
    rax = v15474;

    // 0x141086586: add rdx, rax
    rdx = v15500;

    // 0x141086590: add rax, rdx
    rax = v15508;

    // 0x14108659b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v10126;

    // 0x1410865a2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11977;

    // 0x1410865d0: sub rcx, rax
    rcx = v15586;

    // 0x1410865e4: add rax, qword ptr [rbp - 0x68]
    rax = v12286;

    // 0x1410865e8: add rax, rdx
    rax = v15620;

    // 0x1410865f3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v11958;

    // 0x14108660a: mov r10, qword ptr [rbp - 0x40]
    r10 = v13904;

    // 0x141086615: add rax, rcx
    rax = v15659;

    // 0x14108661f: mov r8, qword ptr [rbp - 0xb0]
    r8 = v10355;

    // 0x141086626: add rcx, rsi
    rcx = v15547;

    // 0x141086639: mov r11, qword ptr [rbp - 0x108]
    r11 = v14020;

    // 0x141086644: add rdx, rax
    rdx = v15705;

    // 0x141086675: mov rsi, r9
    rsi = v15472;

    // 0x141086694: add rcx, rsi
    rcx = v15781;

    // 0x14108669b: sub rsi, rcx
    rsi = v15777;

    // 0x1410866a8: add rdx, rsi
    rdx = v15803;

    // 0x1410866b0: sub rsi, rdx
    rsi = v15795;

    // 0x1410866b3: mov r9, rsi
    r9 = v15817;

    // 0x1410866c0: add rsi, r9
    rsi = v15827;

    // 0x1410866c7: sub r9, rsi
    r9 = v15825;

    // 0x1410866d4: add rdi, r9
    rdi = v15849;

    // 0x1410866db: add rax, r8
    rax = v15685;

    // 0x1410866de: add rax, rcx
    rax = v15863;

    // 0x1410866e1: add rax, rdx
    rax = v15871;

    // 0x1410866e4: add rax, rsi
    rax = v15879;

    // 0x1410866e7: add rax, rdi
    rax = v15887;

    // 0x141086701: pop rbp
    rbp = v9205;

    // 0x1403941fd: mov rsp, r12
    rsp = v15399;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15305;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7948;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v15318;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14530;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8224;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14972;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v15364;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15079;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v15261;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15435;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15528;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8814;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039420d: ret
    rsp = 0x7fff001ff540;

    // 0x1403e9ad2: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x1403e9ad7;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t186;
    *(uint8_t*)0x7fff001fee4e = t187;
    *(uint8_t*)0x7fff001fee4d = t188;
    *(uint8_t*)0x7fff001fee4c = t189;
    *(uint8_t*)0x7fff001fee4b = t190;
    *(uint8_t*)0x7fff001fee4a = t191;
    *(uint8_t*)0x7fff001fee49 = t192;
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
    *(uint8_t*)0x7fff001fee77 = t193;
    *(uint8_t*)0x7fff001fee76 = t194;
    *(uint8_t*)0x7fff001fee75 = t195;
    *(uint8_t*)0x7fff001fee74 = t196;
    *(uint8_t*)0x7fff001fee73 = t197;
    *(uint8_t*)0x7fff001fee72 = t198;
    *(uint8_t*)0x7fff001fee71 = t199;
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
    *(uint8_t*)0x7fff001fee97 = t200;
    *(uint8_t*)0x7fff001fee96 = t201;
    *(uint8_t*)0x7fff001fee95 = t202;
    *(uint8_t*)0x7fff001fee94 = t203;
    *(uint8_t*)0x7fff001fee93 = t204;
    *(uint8_t*)0x7fff001fee92 = t205;
    *(uint8_t*)0x7fff001fee91 = t206;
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
    *(uint8_t*)0x7fff001feecf = t207;
    *(uint8_t*)0x7fff001feece = t208;
    *(uint8_t*)0x7fff001feecd = t209;
    *(uint8_t*)0x7fff001feecc = t210;
    *(uint8_t*)0x7fff001feecb = t211;
    *(uint8_t*)0x7fff001feeca = t212;
    *(uint8_t*)0x7fff001feec9 = t213;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t214;
    *(uint8_t*)0x7fff001fee26 = t215;
    *(uint8_t*)0x7fff001fee25 = t216;
    *(uint8_t*)0x7fff001fee24 = t217;
    *(uint8_t*)0x7fff001fee23 = t218;
    *(uint8_t*)0x7fff001fee22 = t219;
    *(uint8_t*)0x7fff001fee21 = t220;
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
    *(uint8_t*)0x7fff001fef2f = t221;
    *(uint8_t*)0x7fff001fef2e = t222;
    *(uint8_t*)0x7fff001fef2d = t223;
    *(uint8_t*)0x7fff001fef2c = t224;
    *(uint8_t*)0x7fff001fef2b = t225;
    *(uint8_t*)0x7fff001fef2a = t226;
    *(uint8_t*)0x7fff001fef29 = t227;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t228;
    *(uint8_t*)0x7fff001fef3e = t229;
    *(uint8_t*)0x7fff001fef3d = t230;
    *(uint8_t*)0x7fff001fef3c = t231;
    *(uint8_t*)0x7fff001fef3b = t232;
    *(uint8_t*)0x7fff001fef3a = t233;
    *(uint8_t*)0x7fff001fef39 = t234;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t235;
    *(uint8_t*)0x7fff001fef46 = t236;
    *(uint8_t*)0x7fff001fef45 = t237;
    *(uint8_t*)0x7fff001fef44 = t238;
    *(uint8_t*)0x7fff001fef43 = t239;
    *(uint8_t*)0x7fff001fef42 = t240;
    *(uint8_t*)0x7fff001fef41 = t241;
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
    *(uint8_t*)0x7fff001fef67 = t242;
    *(uint8_t*)0x7fff001fef66 = t243;
    *(uint8_t*)0x7fff001fef65 = t244;
    *(uint8_t*)0x7fff001fef64 = t245;
    *(uint8_t*)0x7fff001fef63 = t246;
    *(uint8_t*)0x7fff001fef62 = t247;
    *(uint8_t*)0x7fff001fef61 = t248;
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
    *(uint8_t*)0x7fff001fef97 = t249;
    *(uint8_t*)0x7fff001fef96 = t250;
    *(uint8_t*)0x7fff001fef95 = t251;
    *(uint8_t*)0x7fff001fef94 = t252;
    *(uint8_t*)0x7fff001fef93 = t253;
    *(uint8_t*)0x7fff001fef92 = t254;
    *(uint8_t*)0x7fff001fef91 = t255;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t256;
    *(uint8_t*)0x7fff001fef9e = t257;
    *(uint8_t*)0x7fff001fef9d = t258;
    *(uint8_t*)0x7fff001fef9c = t259;
    *(uint8_t*)0x7fff001fef9b = t260;
    *(uint8_t*)0x7fff001fef9a = t261;
    *(uint8_t*)0x7fff001fef99 = t262;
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
    *(uint8_t*)0x7fff001fefb7 = t263;
    *(uint8_t*)0x7fff001fefb6 = t264;
    *(uint8_t*)0x7fff001fefb5 = t265;
    *(uint8_t*)0x7fff001fefb4 = t266;
    *(uint8_t*)0x7fff001fefb3 = t267;
    *(uint8_t*)0x7fff001fefb2 = t268;
    *(uint8_t*)0x7fff001fefb1 = t269;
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

    // 0x1403e9ae1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418c2619: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418c262a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bdcdae: push rbp
    *(uint8_t*)0x7fff001fee37 = t242;
    *(uint8_t*)0x7fff001fee36 = t243;
    *(uint8_t*)0x7fff001fee35 = t244;
    *(uint8_t*)0x7fff001fee34 = t245;
    *(uint8_t*)0x7fff001fee33 = t246;
    *(uint8_t*)0x7fff001fee32 = t247;
    *(uint8_t*)0x7fff001fee31 = t248;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bdcdde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x91;
    *(uint8_t*)0x7fff001fedb6 = 0x97;
    *(uint8_t*)0x7fff001fedb5 = 0x5b;
    *(uint8_t*)0x7fff001fedb4 = 0xc;
    *(uint8_t*)0x7fff001fedb3 = 0x6c;
    *(uint8_t*)0x7fff001fedb2 = 0x6b;
    *(uint8_t*)0x7fff001fedb1 = 0x9;
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x140bdcdef: mov qword ptr [rbp - 0x1c0], rbx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0x40;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x3d;
    *(uint64_t*)0x7fff001fec70 = v2792;

    // 0x140bdce9e: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2960;

    // 0x140bdcef0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdcef7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xb8;
    *(uint8_t*)0x7fff001fed8e = 0x55;
    *(uint8_t*)0x7fff001fed8d = 0xa5;
    *(uint8_t*)0x7fff001fed8c = 0xdc;
    *(uint8_t*)0x7fff001fed8b = 0x5a;
    *(uint8_t*)0x7fff001fed8a = 0xef;
    *(uint8_t*)0x7fff001fed89 = 0x2c;
    *(uint64_t*)0x7fff001fed88 = v3133;

    // 0x140bdcf08: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3150;

    // 0x140bdcf1c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa9e094bc18a47b4c;

    // 0x140bdcf22: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3189;

    // 0x140bdcf3c: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x140bdcf48: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t270;
    *(uint8_t*)0x7fff001fecce = t271;
    *(uint8_t*)0x7fff001feccd = t272;
    *(uint8_t*)0x7fff001feccc = t273;
    *(uint8_t*)0x7fff001feccb = t274;
    *(uint8_t*)0x7fff001fecca = t275;
    *(uint8_t*)0x7fff001fecc9 = t276;
    *(uint64_t*)0x7fff001fecc8 = v3255;

    // 0x140bdcf5b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t277;
    *(uint8_t*)0x7fff001fecbe = t278;
    *(uint8_t*)0x7fff001fecbd = t279;
    *(uint8_t*)0x7fff001fecbc = t280;
    *(uint8_t*)0x7fff001fecbb = t281;
    *(uint8_t*)0x7fff001fecba = t282;
    *(uint8_t*)0x7fff001fecb9 = t283;
    *(uint64_t*)0x7fff001fecb8 = v3280;

    // 0x140bdcf67: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v3293;

    // 0x140bdcf73: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t284;
    *(uint8_t*)0x7fff001fecae = t285;
    *(uint8_t*)0x7fff001fecad = t286;
    *(uint8_t*)0x7fff001fecac = t287;
    *(uint8_t*)0x7fff001fecab = t288;
    *(uint8_t*)0x7fff001fecaa = t289;
    *(uint8_t*)0x7fff001feca9 = t290;
    *(uint64_t*)0x7fff001feca8 = v3306;

    // 0x140bdcf8a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3321;

    // 0x140bdcf96: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t291;
    *(uint8_t*)0x7fff001feca6 = t292;
    *(uint8_t*)0x7fff001feca5 = t293;
    *(uint8_t*)0x7fff001feca4 = t294;
    *(uint8_t*)0x7fff001feca3 = t295;
    *(uint8_t*)0x7fff001feca2 = t296;
    *(uint8_t*)0x7fff001feca1 = t297;
    *(uint64_t*)0x7fff001feca0 = v3334;

    // 0x140bdcfa5: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t298;
    *(uint8_t*)0x7fff001fec9e = t299;
    *(uint8_t*)0x7fff001fec9d = t300;
    *(uint8_t*)0x7fff001fec9c = t301;
    *(uint8_t*)0x7fff001fec9b = t302;
    *(uint8_t*)0x7fff001fec9a = t303;
    *(uint8_t*)0x7fff001fec99 = t304;
    *(uint64_t*)0x7fff001fec98 = v3347;

    // 0x140bdcfb4: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t305;
    *(uint8_t*)0x7fff001fec96 = t306;
    *(uint8_t*)0x7fff001fec95 = t307;
    *(uint8_t*)0x7fff001fec94 = t308;
    *(uint8_t*)0x7fff001fec93 = t309;
    *(uint8_t*)0x7fff001fec92 = t310;
    *(uint8_t*)0x7fff001fec91 = t311;
    *(uint64_t*)0x7fff001fec90 = v3360;

    // 0x140bdcfc3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t312;
    *(uint8_t*)0x7fff001fed96 = t313;
    *(uint8_t*)0x7fff001fed95 = t314;
    *(uint8_t*)0x7fff001fed94 = t315;
    *(uint8_t*)0x7fff001fed93 = t316;
    *(uint8_t*)0x7fff001fed92 = t317;
    *(uint8_t*)0x7fff001fed91 = t318;
    *(uint64_t*)0x7fff001fed90 = v3373;

    // 0x140bdcfd2: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t319;
    *(uint8_t*)0x7fff001fec8e = t320;
    *(uint8_t*)0x7fff001fec8d = t321;
    *(uint8_t*)0x7fff001fec8c = t322;
    *(uint8_t*)0x7fff001fec8b = t323;
    *(uint8_t*)0x7fff001fec8a = t324;
    *(uint8_t*)0x7fff001fec89 = t325;
    *(uint64_t*)0x7fff001fec88 = v3386;

    // 0x140bdcfe1: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t326;
    *(uint8_t*)0x7fff001fec86 = t327;
    *(uint8_t*)0x7fff001fec85 = t328;
    *(uint8_t*)0x7fff001fec84 = t329;
    *(uint8_t*)0x7fff001fec83 = t330;
    *(uint8_t*)0x7fff001fec82 = t331;
    *(uint8_t*)0x7fff001fec81 = t332;
    *(uint64_t*)0x7fff001fec80 = v3399;

    // 0x140bdcff0: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t333;
    *(uint8_t*)0x7fff001fec7e = t334;
    *(uint8_t*)0x7fff001fec7d = t335;
    *(uint8_t*)0x7fff001fec7c = t336;
    *(uint8_t*)0x7fff001fec7b = t337;
    *(uint8_t*)0x7fff001fec7a = t338;
    *(uint8_t*)0x7fff001fec79 = t339;
    *(uint64_t*)0x7fff001fec78 = v3412;

    // 0x140bdd005: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3427;

    // 0x140bdd025: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3465;

    // 0x140bdd042: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3500;

    // 0x140bdd05c: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3535;

    // 0x140bdd063: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3553;

    // 0x140bdd06a: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3525;

    // 0x140bdd079: mov edx, eax
    *(bytes<0>*)<sym> = t340;

    // 0x140bdd07b: and edx, esi
    *(bytes<0>*)<sym> = t341;

    // 0x140bdd07d: shl edx, 3
    *(bytes<0>*)<sym> = t342;

    // 0x140bdd080: mov esi, eax
    *(bytes<0>*)<sym> = t340;

    // 0x140bdd082: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t343;
    *(uint8_t*)0x7fff001feda6 = t344;
    *(uint8_t*)0x7fff001feda5 = t345;
    *(uint8_t*)0x7fff001feda4 = t346;
    *(uint8_t*)0x7fff001feda3 = t347;
    *(uint8_t*)0x7fff001feda2 = t348;
    *(uint8_t*)0x7fff001feda1 = t349;
    *(uint64_t*)0x7fff001feda0 = v3319;

    // 0x140bdd089: and esi, 0x7ffe0000
    *(bytes<0>*)<sym> = t350;

    // 0x140bdd095: cmp rdx, r13
    *(bytes<0>*)<sym> = t351;

    // 0x140bdd09b: shr eax, 0x1f
    *(bytes<0>*)<sym> = t352;

    // 0x140bdd09e: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t353;
    *(uint8_t*)0x7fff001fee0a = t354;
    *(uint8_t*)0x7fff001fee09 = t355;
    *(uint32_t*)0x7fff001fee08 = v3648;

    // 0x140bdd0a1: add ebx, eax
    *(bytes<0>*)<sym> = t356;

    // 0x140bdd0e5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t357;
    *(uint8_t*)0x7fff001fedde = t358;
    *(uint8_t*)0x7fff001feddd = t359;
    *(uint8_t*)0x7fff001feddc = t360;
    *(uint8_t*)0x7fff001feddb = t361;
    *(uint8_t*)0x7fff001fedda = t362;
    *(uint8_t*)0x7fff001fedd9 = t363;
    *(uint64_t*)0x7fff001fedd8 = v3729;

    // 0x140bdd0fc: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x82;
    *(uint8_t*)0x7fff001fecea = 0xb6;
    *(uint8_t*)0x7fff001fece9 = 0x41;
    *(uint64_t*)0x7fff001fece8 = v3764;

    // 0x140bdd106: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x140bdd11a: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0xd0;
    *(uint8_t*)0x7fff001fecd2 = 0x78;
    *(uint8_t*)0x7fff001fecd1 = 0x42;
    *(uint64_t*)0x7fff001fecd0 = v3749;

    // 0x140bdd121: cmp r9, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdd12a: cmp r14, r9
    *(bytes<0>*)<sym> = 0x52ce03a9;

    // 0x140bdd132: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3831;

    // 0x140bdd171: shr ebx, 1
    *(bytes<0>*)<sym> = t364;

    // 0x140bdd191: cmp qword ptr [rbp - 0x30], r15
    *(bytes<0>*)<sym> = v3500;

    // 0x140bdd198: cmp r11, r15
    *(bytes<0>*)<sym> = v3963;

    // 0x140bdd19e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4003;

    // 0x140bdd1b2: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x82;
    *(uint8_t*)0x7fff001fecfa = 0xb6;
    *(uint8_t*)0x7fff001fecf9 = 0x41;
    *(uint64_t*)0x7fff001fecf8 = v4044;

    // 0x140bdd1bb: cmp rdx, r14
    *(bytes<0>*)<sym> = 0xffffffff5f6ffaae;

    // 0x140bdd1c3: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x140bdd1c6: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4029;

    // 0x140bdd1de: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x1;
    *(uint8_t*)0x7fff001fedca = 0x20;
    *(uint8_t*)0x7fff001fedc9 = 0x1d;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1201d00;

    // 0x140bdd1e7: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0xd;
    *(uint8_t*)0x7fff001fed0a = 0x27;
    *(uint8_t*)0x7fff001fed09 = 0x1e;
    *(uint64_t*)0x7fff001fed08 = v4117;

    // 0x140bdd1ee: cmp rdi, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t365;

    // 0x140bdd1f2: adc ebx, esi
    *(bytes<0>*)<sym> = t366;

    // 0x140bdd1f7: cmp rax, rdi
    *(bytes<0>*)<sym> = t367;

    // 0x140bdd1fa: adc ebx, r10d
    *(bytes<0>*)<sym> = t368;

    // 0x140bdd1ff: sub ebx, ecx
    *(bytes<0>*)<sym> = t369;

    // 0x140bdd20f: mov eax, r15d
    *(bytes<0>*)<sym> = t370;

    // 0x140bdd212: neg eax
    *(bytes<0>*)<sym> = t371;

    // 0x140bdd219: and eax, edx
    *(bytes<0>*)<sym> = t372;

    // 0x140bdd220: sub ecx, r15d
    *(bytes<0>*)<sym> = t373;

    // 0x140bdd223: and ecx, edx
    *(bytes<0>*)<sym> = t374;

    // 0x140bdd232: mov edx, r15d
    *(bytes<0>*)<sym> = t370;

    // 0x140bdd235: shr edx, 0x11
    *(bytes<0>*)<sym> = t375;

    // 0x140bdd238: cmp eax, 1
    *(bytes<0>*)<sym> = t376;

    // 0x140bdd23f: cmp ecx, eax
    *(bytes<0>*)<sym> = t377;

    // 0x140bdd245: neg edx
    *(bytes<0>*)<sym> = t378;

    // 0x140bdd247: shr edx, 0xe
    *(bytes<0>*)<sym> = t379;

    // 0x140bdd24a: and edx, 1
    *(bytes<0>*)<sym> = t380;

    // 0x140bdd259: mov eax, r15d
    *(bytes<0>*)<sym> = t370;

    // 0x140bdd34a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4620;

    // 0x140bdd3b9: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = t353;
    *(uint8_t*)0x7fff001fee0a = t354;
    *(uint8_t*)0x7fff001fee09 = t355;
    *(uint32_t*)0x7fff001fee08 = t381;

    // 0x140bdd3bf: movzx edx, cl
    *(bytes<0>*)<sym> = t382;
    *(bytes<0>*)<sym> = t383;

    // 0x140bdd3c2: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t384;
    *(uint8_t*)0x7fff001fecf6 = t385;
    *(uint8_t*)0x7fff001fecf5 = t386;
    *(uint8_t*)0x7fff001fecf4 = t387;
    *(uint8_t*)0x7fff001fecf3 = t388;
    *(uint8_t*)0x7fff001fecf2 = t389;
    *(uint8_t*)0x7fff001fecf1 = t390;
    *(uint64_t*)0x7fff001fecf0 = v4790;

    // 0x140bdd3dd: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x24;
    *(uint8_t*)0x7fff001fed46 = 0x32;
    *(uint8_t*)0x7fff001fed45 = 0xfc;
    *(uint8_t*)0x7fff001fed44 = 0xf1;
    *(uint8_t*)0x7fff001fed43 = 0x7b;
    *(uint8_t*)0x7fff001fed42 = 0x84;
    *(uint8_t*)0x7fff001fed41 = 0x1f;
    *(uint64_t*)0x7fff001fed40 = v4819;

    // 0x140bdd3e8: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140bdd428: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x46;
    *(uint8_t*)0x7fff001fed4e = 0xe4;
    *(uint8_t*)0x7fff001fed4d = 0xb7;
    *(uint8_t*)0x7fff001fed4c = 0x14;
    *(uint8_t*)0x7fff001fed4b = 0x16;
    *(uint8_t*)0x7fff001fed4a = 0xfb;
    *(uint8_t*)0x7fff001fed49 = 0xfb;
    *(uint64_t*)0x7fff001fed48 = v4903;

    // 0x140bdd433: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140bdd473: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x7d;
    *(uint8_t*)0x7fff001fed5e = 0xec;
    *(uint8_t*)0x7fff001fed5d = 0xbe;
    *(uint8_t*)0x7fff001fed5c = 0x7f;
    *(uint8_t*)0x7fff001fed5b = 0xcb;
    *(uint8_t*)0x7fff001fed5a = 0x93;
    *(uint8_t*)0x7fff001fed59 = 0xb3;
    *(uint64_t*)0x7fff001fed58 = v4987;

    // 0x140bdd482: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x140bdd48e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5025;

    // 0x140bdd4be: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5084;

    // 0x140bdd50d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xc9;
    *(uint8_t*)0x7fff001fed36 = 0x6a;
    *(uint8_t*)0x7fff001fed35 = 0x96;
    *(uint8_t*)0x7fff001fed34 = 0xa2;
    *(uint8_t*)0x7fff001fed33 = 0x6f;
    *(uint8_t*)0x7fff001fed32 = 0x5f;
    *(uint8_t*)0x7fff001fed31 = 0x44;
    *(uint64_t*)0x7fff001fed30 = v5164;

    // 0x140bdd521: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5184;

    // 0x140bdd532: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v5184;

    // 0x140bdd56e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5267;

    // 0x140bdd5aa: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5331;

    // 0x140bdd5e6: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5395;

    // 0x140bdd625: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5459;

    // 0x140bdd664: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5523;

    // 0x140bdd6a3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5587;

    // 0x140bdd6e2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5651;

    // 0x140bdd71e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5713;

    // 0x140bdd754: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5769;

    // 0x140bdd779: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5810;

    // 0x140bdd84f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4c593dd44441f5ed;

    // 0x140bdd856: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6077;

    // 0x140bdd908: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6285;

    // 0x140bdd935: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6336;

    // 0x140bdd978: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6416;

    // 0x140bdd986: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x99;
    *(uint8_t*)0x7fff001fed76 = 0x36;
    *(uint8_t*)0x7fff001fed75 = 0x28;
    *(uint8_t*)0x7fff001fed74 = 0xb3;
    *(uint8_t*)0x7fff001fed73 = 0x59;
    *(uint8_t*)0x7fff001fed72 = 0x18;
    *(uint8_t*)0x7fff001fed71 = 0x20;
    *(uint64_t*)0x7fff001fed70 = v6445;

    // 0x140bdd997: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xb8;
    *(uint8_t*)0x7fff001fee16 = 0x55;
    *(uint8_t*)0x7fff001fee15 = 0xa5;
    *(uint8_t*)0x7fff001fee14 = 0xdc;
    *(uint8_t*)0x7fff001fee13 = 0x5a;
    *(uint8_t*)0x7fff001fee12 = 0xef;
    *(uint8_t*)0x7fff001fee11 = 0x2c;
    *(uint64_t*)0x7fff001fee10 = v6465;

    // 0x140bdda1a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x38b22ef8adb346d6;

    // 0x140bdda5a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6d74c3c0260c7735;

    // 0x140bdda5d: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140bdda9d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x368c2d1ed91d6dd4;

    // 0x140bddb9e: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7081;

    // 0x140bddc24: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xa4;
    *(uint8_t*)0x7fff001fede6 = 0x2f;
    *(uint8_t*)0x7fff001fede5 = 0x9f;
    *(uint8_t*)0x7fff001fede4 = 0xfa;
    *(uint8_t*)0x7fff001fede3 = 0x21;
    *(uint8_t*)0x7fff001fede2 = 0xbc;
    *(uint8_t*)0x7fff001fede1 = 0xb5;
    *(uint64_t*)0x7fff001fede0 = v7254;

    // 0x140bddc5e: cmp r15, qword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bddd89: movzx ecx, cl
    *(bytes<0>*)<sym> = t391;
    *(bytes<0>*)<sym> = t392;

    // 0x140bddd8c: and ecx, edi
    *(bytes<0>*)<sym> = t393;

    // 0x140bdddea: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7789;

    // 0x140bdddfc: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = 0xa4;
    *(uint8_t*)0x7fff001fee46 = 0x2f;
    *(uint8_t*)0x7fff001fee45 = 0x9f;
    *(uint8_t*)0x7fff001fee44 = 0xfa;
    *(uint8_t*)0x7fff001fee43 = 0x21;
    *(uint8_t*)0x7fff001fee42 = 0xbc;
    *(uint8_t*)0x7fff001fee41 = 0xb5;
    *(uint64_t*)0x7fff001fee40 = v7262;

    // 0x140bdde00: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t394;
    *(uint8_t*)0x7fff001fee4e = t395;
    *(uint8_t*)0x7fff001fee4d = t396;
    *(uint8_t*)0x7fff001fee4c = t397;
    *(uint8_t*)0x7fff001fee4b = t398;
    *(uint8_t*)0x7fff001fee4a = t399;
    *(uint8_t*)0x7fff001fee49 = t400;
    *(uint64_t*)0x7fff001fee48 = v7811;

    // 0x140bdde38: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7787;

    // 0x140bdde5c: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t401;
    *(uint8_t*)0x7fff001fee76 = t402;
    *(uint8_t*)0x7fff001fee75 = t403;
    *(uint8_t*)0x7fff001fee74 = t404;
    *(uint8_t*)0x7fff001fee73 = t405;
    *(uint8_t*)0x7fff001fee72 = t406;
    *(uint8_t*)0x7fff001fee71 = t407;
    *(uint64_t*)0x7fff001fee70 = v7948;

    // 0x140bdde79: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v7983;

    // 0x140bddeb4: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v8059;

    // 0x140bddeee: cmp sil, bl
    *(bytes<0>*)<sym> = t408;

    // 0x140bddef5: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8094;

    // 0x140bddefd: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bddf20: movzx r8d, r8b
    *(bytes<0>*)<sym> = t409;
    *(bytes<0>*)<sym> = t410;

    // 0x140bddf31: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t411;
    *(uint8_t*)0x7fff001fef2e = t412;
    *(uint8_t*)0x7fff001fef2d = t413;
    *(uint8_t*)0x7fff001fef2c = t414;
    *(uint8_t*)0x7fff001fef2b = t415;
    *(uint8_t*)0x7fff001fef2a = t416;
    *(uint8_t*)0x7fff001fef29 = t417;
    *(uint64_t*)0x7fff001fef28 = v8224;

    // 0x140bde041: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8543;

    // 0x140bde080: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v8614;

    // 0x140bde0a4: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t418;
    *(uint8_t*)0x7fff001fef46 = t419;
    *(uint8_t*)0x7fff001fef45 = t420;
    *(uint8_t*)0x7fff001fef44 = t421;
    *(uint8_t*)0x7fff001fef43 = t422;
    *(uint8_t*)0x7fff001fef42 = t423;
    *(uint8_t*)0x7fff001fef41 = t424;
    *(uint64_t*)0x7fff001fef40 = v8645;

    // 0x140bde0c1: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v8680;

    // 0x140bde0de: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8715;

    // 0x140bde0fe: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8750;

    // 0x140bde142: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t425;
    *(uint8_t*)0x7fff001fefb6 = t426;
    *(uint8_t*)0x7fff001fefb5 = t427;
    *(uint8_t*)0x7fff001fefb4 = t428;
    *(uint8_t*)0x7fff001fefb3 = t429;
    *(uint8_t*)0x7fff001fefb2 = t430;
    *(uint8_t*)0x7fff001fefb1 = t431;
    *(uint64_t*)0x7fff001fefb0 = v8814;

    // 0x140bde1c5: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8963;

    // 0x140bde1fe: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x5;
    *(uint64_t*)0x7fff001fefe0 = v9023;

    // 0x140bde21e: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x46;
    *(uint8_t*)0x7fff001fefe9 = 0x2d;
    *(uint64_t*)0x7fff001fefe8 = v9054;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v9209;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff50f = 0x0;
    *(uint8_t*)0x7fff001ff50e = 0x0;
    *(uint8_t*)0x7fff001ff50d = 0x0;
    *(uint8_t*)0x7fff001ff50c = 0x0;
    *(uint8_t*)0x7fff001ff50b = 0x0;
    *(uint8_t*)0x7fff001ff50a = 0x0;
    *(uint8_t*)0x7fff001ff509 = 0x0;
    *(uint128_t*)0x7fff001ff508 = 0x0;
    *(uint8_t*)0x7fff001ff507 = 0x0;
    *(uint8_t*)0x7fff001ff506 = 0x0;
    *(uint8_t*)0x7fff001ff505 = 0x0;
    *(uint8_t*)0x7fff001ff504 = 0x0;
    *(uint8_t*)0x7fff001ff503 = 0x0;
    *(uint8_t*)0x7fff001ff502 = 0x0;
    *(uint8_t*)0x7fff001ff501 = 0x0;
    *(uint8_t*)0x7fff001ff500 = 0x0;
    *(uint8_t*)0x7fff001ff4ff = 0x0;
    *(uint8_t*)0x7fff001ff4fe = 0x0;
    *(uint8_t*)0x7fff001ff4fd = 0x0;
    *(uint8_t*)0x7fff001ff4fc = 0x0;
    *(uint8_t*)0x7fff001ff4fb = 0x0;
    *(uint8_t*)0x7fff001ff4fa = 0x0;
    *(uint8_t*)0x7fff001ff4f9 = 0x0;
    *(uint128_t*)0x7fff001ff4f8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t432;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff4f7 = v2644;
    *(uint8_t*)0x7fff001ff4f6 = v2645;
    *(uint8_t*)0x7fff001ff4f5 = v2646;
    *(uint8_t*)0x7fff001ff4f4 = v2647;
    *(uint8_t*)0x7fff001ff4f3 = v2648;
    *(uint8_t*)0x7fff001ff4f2 = v2649;
    *(uint8_t*)0x7fff001ff4f1 = v2650;
    *(uint8_t*)0x7fff001ff4f0 = v2651;
    *(uint8_t*)0x7fff001ff4ef = v8823;
    *(uint8_t*)0x7fff001ff4ee = v8824;
    *(uint8_t*)0x7fff001ff4ed = v8825;
    *(uint8_t*)0x7fff001ff4ec = v8826;
    *(uint8_t*)0x7fff001ff4eb = v8827;
    *(uint8_t*)0x7fff001ff4ea = v8828;
    *(uint8_t*)0x7fff001ff4e9 = v8829;
    *(uint128_t*)0x7fff001ff4e8 = v9295;
    *(uint8_t*)0x7fff001ff4e7 = 0x0;
    *(uint8_t*)0x7fff001ff4e6 = 0x0;
    *(uint8_t*)0x7fff001ff4e5 = 0x0;
    *(uint8_t*)0x7fff001ff4e4 = 0x0;
    *(uint8_t*)0x7fff001ff4e3 = 0x0;
    *(uint8_t*)0x7fff001ff4e2 = 0x0;
    *(uint8_t*)0x7fff001ff4e1 = 0x0;
    *(uint8_t*)0x7fff001ff4e0 = 0x0;
    *(uint8_t*)0x7fff001ff4df = 0x0;
    *(uint8_t*)0x7fff001ff4de = 0x0;
    *(uint8_t*)0x7fff001ff4dd = 0x0;
    *(uint8_t*)0x7fff001ff4dc = 0x0;
    *(uint8_t*)0x7fff001ff4db = 0x0;
    *(uint8_t*)0x7fff001ff4da = 0x0;
    *(uint8_t*)0x7fff001ff4d9 = 0x0;
    *(uint128_t*)0x7fff001ff4d8 = 0x0;
    *(uint128_t*)0x7fff001ff4c8 = 0x0;
    *(uint8_t*)0x7fff001ff4c7 = 0x0;
    *(uint8_t*)0x7fff001ff4c6 = 0x0;
    *(uint8_t*)0x7fff001ff4c5 = 0x0;
    *(uint8_t*)0x7fff001ff4c4 = 0x0;
    *(uint8_t*)0x7fff001ff4c3 = 0x0;
    *(uint8_t*)0x7fff001ff4c2 = 0x0;
    *(uint8_t*)0x7fff001ff4c1 = 0x0;
    *(uint8_t*)0x7fff001ff4c0 = 0x0;
    *(uint8_t*)0x7fff001ff4bf = 0x0;
    *(uint8_t*)0x7fff001ff4be = 0x0;
    *(uint8_t*)0x7fff001ff4bd = 0x0;
    *(uint8_t*)0x7fff001ff4bc = 0x0;
    *(uint8_t*)0x7fff001ff4bb = 0x0;
    *(uint8_t*)0x7fff001ff4ba = 0x0;
    *(uint8_t*)0x7fff001ff4b9 = 0x0;
    *(uint128_t*)0x7fff001ff4b8 = 0x0;
    *(uint8_t*)0x7fff001ff4b7 = 0x0;
    *(uint8_t*)0x7fff001ff4b6 = 0x0;
    *(uint8_t*)0x7fff001ff4b5 = 0x0;
    *(uint8_t*)0x7fff001ff4b4 = 0x0;
    *(uint8_t*)0x7fff001ff4b3 = 0x0;
    *(uint8_t*)0x7fff001ff4b2 = 0x0;
    *(uint8_t*)0x7fff001ff4b1 = 0x0;
    *(uint8_t*)0x7fff001ff4b0 = 0x0;
    *(uint8_t*)0x7fff001ff4af = 0x0;
    *(uint8_t*)0x7fff001ff4ae = 0x0;
    *(uint8_t*)0x7fff001ff4ad = 0x0;
    *(uint8_t*)0x7fff001ff4ac = 0x0;
    *(uint8_t*)0x7fff001ff4ab = 0x0;
    *(uint8_t*)0x7fff001ff4aa = 0x0;
    *(uint8_t*)0x7fff001ff4a9 = 0x0;
    *(uint128_t*)0x7fff001ff4a8 = 0x0;
    *(uint8_t*)0x7fff001ff4a7 = 0x0;
    *(uint8_t*)0x7fff001ff4a6 = 0x0;
    *(uint8_t*)0x7fff001ff4a5 = 0x0;
    *(uint8_t*)0x7fff001ff4a4 = 0x0;
    *(uint8_t*)0x7fff001ff4a3 = 0x0;
    *(uint8_t*)0x7fff001ff4a2 = 0x0;
    *(uint8_t*)0x7fff001ff4a1 = 0x0;
    *(uint8_t*)0x7fff001ff4a0 = 0x0;
    *(uint128_t*)0x7fff001ff498 = 0x0;
    *(uint8_t*)0x7fff001ff497 = 0x0;
    *(uint8_t*)0x7fff001ff496 = 0x0;
    *(uint8_t*)0x7fff001ff495 = 0x0;
    *(uint8_t*)0x7fff001ff494 = 0x0;
    *(uint8_t*)0x7fff001ff493 = 0x0;
    *(uint8_t*)0x7fff001ff492 = 0x0;
    *(uint8_t*)0x7fff001ff491 = 0x0;
    *(uint8_t*)0x7fff001ff490 = 0x0;
    *(uint8_t*)0x7fff001ff48f = 0x0;
    *(uint8_t*)0x7fff001ff48e = 0x0;
    *(uint8_t*)0x7fff001ff48d = 0x0;
    *(uint8_t*)0x7fff001ff48c = 0x0;
    *(uint8_t*)0x7fff001ff48b = 0x0;
    *(uint8_t*)0x7fff001ff48a = 0x0;
    *(uint8_t*)0x7fff001ff489 = 0x0;
    *(uint128_t*)0x7fff001ff488 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t433;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff487 = v2494;
    *(uint8_t*)0x7fff001ff486 = v2495;
    *(uint8_t*)0x7fff001ff485 = v2496;
    *(uint8_t*)0x7fff001ff484 = v2497;
    *(uint8_t*)0x7fff001ff483 = v2498;
    *(uint8_t*)0x7fff001ff482 = v2499;
    *(uint8_t*)0x7fff001ff481 = v2500;
    *(uint8_t*)0x7fff001ff480 = v2501;
    *(uint8_t*)0x7fff001ff47f = v8654;
    *(uint8_t*)0x7fff001ff47e = v8655;
    *(uint8_t*)0x7fff001ff47d = v8656;
    *(uint8_t*)0x7fff001ff47c = v8657;
    *(uint8_t*)0x7fff001ff47b = v8658;
    *(uint8_t*)0x7fff001ff47a = v8659;
    *(uint8_t*)0x7fff001ff479 = v8660;
    *(uint128_t*)0x7fff001ff478 = v9506;
    *(uint128_t*)0x7fff001ff468 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t434;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff467 = v8233;
    *(uint8_t*)0x7fff001ff466 = v8234;
    *(uint8_t*)0x7fff001ff465 = v8235;
    *(uint8_t*)0x7fff001ff464 = v8236;
    *(uint8_t*)0x7fff001ff463 = v8237;
    *(uint8_t*)0x7fff001ff462 = v8238;
    *(uint8_t*)0x7fff001ff461 = v8239;
    *(uint8_t*)0x7fff001ff460 = v8240;
    *(uint8_t*)0x7fff001ff45f = v2431;
    *(uint8_t*)0x7fff001ff45e = v2432;
    *(uint8_t*)0x7fff001ff45d = v2433;
    *(uint8_t*)0x7fff001ff45c = v2434;
    *(uint8_t*)0x7fff001ff45b = v2435;
    *(uint8_t*)0x7fff001ff45a = v2436;
    *(uint8_t*)0x7fff001ff459 = v2437;
    *(uint128_t*)0x7fff001ff458 = v9567;
    *(uint8_t*)0x7fff001ff457 = 0x0;
    *(uint8_t*)0x7fff001ff456 = 0x0;
    *(uint8_t*)0x7fff001ff455 = 0x0;
    *(uint8_t*)0x7fff001ff454 = 0x0;
    *(uint8_t*)0x7fff001ff453 = 0x0;
    *(uint8_t*)0x7fff001ff452 = 0x0;
    *(uint8_t*)0x7fff001ff451 = 0x0;
    *(uint8_t*)0x7fff001ff450 = 0x0;
    *(uint8_t*)0x7fff001ff44f = 0x0;
    *(uint8_t*)0x7fff001ff44e = 0x0;
    *(uint8_t*)0x7fff001ff44d = 0x0;
    *(uint8_t*)0x7fff001ff44c = 0x0;
    *(uint8_t*)0x7fff001ff44b = 0x0;
    *(uint8_t*)0x7fff001ff44a = 0x0;
    *(uint8_t*)0x7fff001ff449 = 0x0;
    *(uint128_t*)0x7fff001ff448 = 0x0;
    *(uint8_t*)0x7fff001ff447 = 0x0;
    *(uint8_t*)0x7fff001ff446 = 0x0;
    *(uint8_t*)0x7fff001ff445 = 0x0;
    *(uint8_t*)0x7fff001ff444 = 0x0;
    *(uint8_t*)0x7fff001ff443 = 0x0;
    *(uint8_t*)0x7fff001ff442 = 0x0;
    *(uint8_t*)0x7fff001ff441 = 0x0;
    *(uint8_t*)0x7fff001ff440 = 0x0;
    *(uint8_t*)0x7fff001ff43f = 0x0;
    *(uint8_t*)0x7fff001ff43e = 0x0;
    *(uint8_t*)0x7fff001ff43d = 0x0;
    *(uint8_t*)0x7fff001ff43c = 0x1;
    *(uint8_t*)0x7fff001ff43b = 0x40;
    *(uint8_t*)0x7fff001ff43a = 0x0;
    *(uint8_t*)0x7fff001ff439 = 0x3d;
    *(uint128_t*)0x7fff001ff438 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff437 = 0x0;
    *(uint8_t*)0x7fff001ff436 = 0x0;
    *(uint8_t*)0x7fff001ff435 = 0x0;
    *(uint8_t*)0x7fff001ff434 = 0x0;
    *(uint8_t*)0x7fff001ff433 = 0x0;
    *(uint8_t*)0x7fff001ff432 = 0x0;
    *(uint8_t*)0x7fff001ff431 = 0x0;
    *(uint8_t*)0x7fff001ff430 = 0x0;
    *(uint8_t*)0x7fff001ff42f = 0x0;
    *(uint8_t*)0x7fff001ff42e = 0x0;
    *(uint8_t*)0x7fff001ff42d = 0x0;
    *(uint8_t*)0x7fff001ff42c = 0x0;
    *(uint8_t*)0x7fff001ff42b = 0x0;
    *(uint8_t*)0x7fff001ff42a = 0x0;
    *(uint8_t*)0x7fff001ff429 = 0x0;
    *(uint128_t*)0x7fff001ff428 = 0x0;
    *(uint8_t*)0x7fff001ff41f = 0x0;
    *(uint8_t*)0x7fff001ff41e = 0x0;
    *(uint8_t*)0x7fff001ff41d = 0x0;
    *(uint8_t*)0x7fff001ff41c = 0x0;
    *(uint8_t*)0x7fff001ff41b = 0x0;
    *(uint8_t*)0x7fff001ff41a = 0x0;
    *(uint8_t*)0x7fff001ff419 = 0x0;
    *(uint128_t*)0x7fff001ff418 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff417 = 0x0;
    *(uint8_t*)0x7fff001ff416 = 0x0;
    *(uint8_t*)0x7fff001ff415 = 0x0;
    *(uint8_t*)0x7fff001ff414 = 0x0;
    *(uint8_t*)0x7fff001ff413 = 0x0;
    *(uint8_t*)0x7fff001ff412 = 0x0;
    *(uint8_t*)0x7fff001ff411 = 0x0;
    *(uint8_t*)0x7fff001ff410 = 0x0;
    *(uint8_t*)0x7fff001ff40f = 0x0;
    *(uint8_t*)0x7fff001ff40e = 0x0;
    *(uint8_t*)0x7fff001ff40d = 0x0;
    *(uint8_t*)0x7fff001ff40c = 0x0;
    *(uint8_t*)0x7fff001ff40b = 0x0;
    *(uint8_t*)0x7fff001ff40a = 0x0;
    *(uint8_t*)0x7fff001ff409 = 0x0;
    *(uint128_t*)0x7fff001ff408 = 0x2;
    *(uint8_t*)0x7fff001ff3ff = 0x0;
    *(uint8_t*)0x7fff001ff3fe = 0x0;
    *(uint8_t*)0x7fff001ff3fd = 0x0;
    *(uint8_t*)0x7fff001ff3fc = 0x0;
    *(uint8_t*)0x7fff001ff3fb = 0x0;
    *(uint8_t*)0x7fff001ff3fa = 0x0;
    *(uint8_t*)0x7fff001ff3f9 = 0x0;
    *(uint128_t*)0x7fff001ff3f8 = 0x0;
    *(uint8_t*)0x7fff001ff3f7 = 0x0;
    *(uint8_t*)0x7fff001ff3f6 = 0x0;
    *(uint8_t*)0x7fff001ff3f5 = 0x0;
    *(uint8_t*)0x7fff001ff3f4 = 0x0;
    *(uint8_t*)0x7fff001ff3f3 = 0x0;
    *(uint8_t*)0x7fff001ff3f2 = 0x0;
    *(uint8_t*)0x7fff001ff3f1 = 0x0;
    *(uint8_t*)0x7fff001ff3f0 = 0x0;
    *(uint8_t*)0x7fff001ff3ef = 0x0;
    *(uint8_t*)0x7fff001ff3ee = 0x0;
    *(uint8_t*)0x7fff001ff3ed = 0x0;
    *(uint8_t*)0x7fff001ff3ec = 0x0;
    *(uint8_t*)0x7fff001ff3eb = 0x0;
    *(uint8_t*)0x7fff001ff3ea = 0x0;
    *(uint8_t*)0x7fff001ff3e9 = 0x0;
    *(uint128_t*)0x7fff001ff3e8 = 0x0;
    *(uint8_t*)0x7fff001ff3e7 = 0x0;
    *(uint8_t*)0x7fff001ff3e6 = 0x0;
    *(uint8_t*)0x7fff001ff3e5 = 0x0;
    *(uint8_t*)0x7fff001ff3e4 = 0x0;
    *(uint8_t*)0x7fff001ff3e3 = 0x0;
    *(uint8_t*)0x7fff001ff3e2 = 0x0;
    *(uint8_t*)0x7fff001ff3e1 = 0x0;
    *(uint8_t*)0x7fff001ff3e0 = 0x0;
    *(uint8_t*)0x7fff001ff3df = 0x0;
    *(uint8_t*)0x7fff001ff3de = 0x0;
    *(uint8_t*)0x7fff001ff3dd = 0x0;
    *(uint8_t*)0x7fff001ff3dc = 0x0;
    *(uint8_t*)0x7fff001ff3db = 0x0;
    *(uint8_t*)0x7fff001ff3da = 0x0;
    *(uint8_t*)0x7fff001ff3d9 = 0x0;
    *(uint128_t*)0x7fff001ff3d8 = 0x0;
    *(uint8_t*)0x7fff001ff3d7 = 0x0;
    *(uint8_t*)0x7fff001ff3d6 = 0x0;
    *(uint8_t*)0x7fff001ff3d5 = 0x0;
    *(uint8_t*)0x7fff001ff3d4 = 0x0;
    *(uint8_t*)0x7fff001ff3d3 = 0x0;
    *(uint8_t*)0x7fff001ff3d2 = 0x0;
    *(uint8_t*)0x7fff001ff3d1 = 0x0;
    *(uint8_t*)0x7fff001ff3d0 = 0x0;
    *(uint128_t*)0x7fff001ff3c8 = 0x0;
    *(uint8_t*)0x7fff001ff3c7 = 0x0;
    *(uint8_t*)0x7fff001ff3c6 = 0x0;
    *(uint8_t*)0x7fff001ff3c5 = 0x0;
    *(uint8_t*)0x7fff001ff3c4 = 0x0;
    *(uint8_t*)0x7fff001ff3c3 = 0x0;
    *(uint8_t*)0x7fff001ff3c2 = 0x0;
    *(uint8_t*)0x7fff001ff3c1 = 0x0;
    *(uint8_t*)0x7fff001ff3c0 = 0x0;
    *(uint8_t*)0x7fff001ff3bf = 0x0;
    *(uint8_t*)0x7fff001ff3be = 0x0;
    *(uint8_t*)0x7fff001ff3bd = 0x0;
    *(uint8_t*)0x7fff001ff3bc = 0x0;
    *(uint8_t*)0x7fff001ff3bb = 0x0;
    *(uint8_t*)0x7fff001ff3ba = 0x0;
    *(uint8_t*)0x7fff001ff3b9 = 0x0;
    *(uint128_t*)0x7fff001ff3b8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t435;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff3b7 = v2143;
    *(uint8_t*)0x7fff001ff3b6 = v2144;
    *(uint8_t*)0x7fff001ff3b5 = v2145;
    *(uint8_t*)0x7fff001ff3b4 = v2146;
    *(uint8_t*)0x7fff001ff3b3 = v2147;
    *(uint8_t*)0x7fff001ff3b2 = v2148;
    *(uint8_t*)0x7fff001ff3b1 = v2149;
    *(uint8_t*)0x7fff001ff3b0 = v2150;
    *(uint8_t*)0x7fff001ff3af = v7957;
    *(uint8_t*)0x7fff001ff3ae = v7958;
    *(uint8_t*)0x7fff001ff3ad = v7959;
    *(uint8_t*)0x7fff001ff3ac = v7960;
    *(uint8_t*)0x7fff001ff3ab = v7961;
    *(uint8_t*)0x7fff001ff3aa = v7962;
    *(uint8_t*)0x7fff001ff3a9 = v7963;
    *(uint128_t*)0x7fff001ff3a8 = v9898;
    *(uint8_t*)0x7fff001ff3a7 = 0x0;
    *(uint8_t*)0x7fff001ff3a6 = 0x0;
    *(uint8_t*)0x7fff001ff3a5 = 0x0;
    *(uint8_t*)0x7fff001ff3a4 = 0x0;
    *(uint8_t*)0x7fff001ff3a3 = 0x0;
    *(uint8_t*)0x7fff001ff3a2 = 0x0;
    *(uint8_t*)0x7fff001ff3a1 = 0x0;
    *(uint8_t*)0x7fff001ff3a0 = 0x0;
    *(uint8_t*)0x7fff001ff39f = 0x0;
    *(uint8_t*)0x7fff001ff39e = 0x0;
    *(uint8_t*)0x7fff001ff39d = 0x0;
    *(uint8_t*)0x7fff001ff39c = 0x0;
    *(uint8_t*)0x7fff001ff39b = 0x0;
    *(uint8_t*)0x7fff001ff39a = 0x0;
    *(uint8_t*)0x7fff001ff399 = 0x0;
    *(uint128_t*)0x7fff001ff398 = 0x0;
    *(uint8_t*)0x7fff001ff397 = 0x0;
    *(uint8_t*)0x7fff001ff396 = 0x0;
    *(uint8_t*)0x7fff001ff395 = 0x0;
    *(uint8_t*)0x7fff001ff394 = 0x0;
    *(uint8_t*)0x7fff001ff393 = 0x0;
    *(uint8_t*)0x7fff001ff392 = 0x0;
    *(uint8_t*)0x7fff001ff391 = 0x0;
    *(uint8_t*)0x7fff001ff390 = 0x0;
    *(uint8_t*)0x7fff001ff38f = 0x0;
    *(uint8_t*)0x7fff001ff38e = 0x0;
    *(uint8_t*)0x7fff001ff38d = 0x0;
    *(uint8_t*)0x7fff001ff38c = 0x0;
    *(uint8_t*)0x7fff001ff38b = 0x0;
    *(uint8_t*)0x7fff001ff38a = 0x0;
    *(uint8_t*)0x7fff001ff389 = 0x0;
    *(uint128_t*)0x7fff001ff388 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t436;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff387 = v7833;
    *(uint8_t*)0x7fff001ff386 = v7834;
    *(uint8_t*)0x7fff001ff385 = v7835;
    *(uint8_t*)0x7fff001ff384 = v7836;
    *(uint8_t*)0x7fff001ff383 = v7837;
    *(uint8_t*)0x7fff001ff382 = v7838;
    *(uint8_t*)0x7fff001ff381 = v7839;
    *(uint8_t*)0x7fff001ff37f = v7822;
    *(uint8_t*)0x7fff001ff37e = v7823;
    *(uint8_t*)0x7fff001ff37d = v7824;
    *(uint8_t*)0x7fff001ff37c = v7825;
    *(uint8_t*)0x7fff001ff37b = v7826;
    *(uint8_t*)0x7fff001ff37a = v7827;
    *(uint8_t*)0x7fff001ff379 = v7828;
    *(uint128_t*)0x7fff001ff378 = v9989;

    // 0x14234811f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff378 = v10044;

    // 0x142348130: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff518 = v10065;

    // 0x1410853d6: push rbp
    *(uint8_t*)0x7fff001ff367 = t437;
    *(uint8_t*)0x7fff001ff366 = t438;
    *(uint8_t*)0x7fff001ff365 = t439;
    *(uint8_t*)0x7fff001ff364 = t440;
    *(uint8_t*)0x7fff001ff363 = t441;
    *(uint8_t*)0x7fff001ff362 = t442;
    *(uint8_t*)0x7fff001ff361 = t443;
    *(uint64_t*)0x7fff001ff360 = v9205;

    // 0x1410853e5: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001ff287 = 0xfe;
    *(uint8_t*)0x7fff001ff286 = 0x65;
    *(uint8_t*)0x7fff001ff285 = 0x54;
    *(uint8_t*)0x7fff001ff284 = 0x68;
    *(uint8_t*)0x7fff001ff283 = 0x7a;
    *(uint8_t*)0x7fff001ff282 = 0x74;
    *(uint8_t*)0x7fff001ff281 = 0x2d;
    *(uint64_t*)0x7fff001ff280 = v10126;

    // 0x1410853f1: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001ff2cf = t444;
    *(uint8_t*)0x7fff001ff2ce = t445;
    *(uint8_t*)0x7fff001ff2cd = t446;
    *(uint8_t*)0x7fff001ff2cc = t447;
    *(uint8_t*)0x7fff001ff2cb = t448;
    *(uint8_t*)0x7fff001ff2ca = t449;
    *(uint8_t*)0x7fff001ff2c9 = t450;
    *(uint64_t*)0x7fff001ff2c8 = v10139;

    // 0x14108543e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x8d31fdfac5c59d22;

    // 0x141085448: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001ff358 = v10212;

    // 0x141085458: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xce2227e9d25f34ea;

    // 0x141085462: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001ff338 = v10244;

    // 0x141085470: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xce2227e9d25f34e9;

    // 0x141085480: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint64_t*)0x7fff001ff288 = v10273;

    // 0x141085494: mov eax, dword ptr [r12 + 0x30]
    *(bytes<0>*)<sym> = t451;

    // 0x141085499: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001ff227 = t452;
    *(uint8_t*)0x7fff001ff226 = t453;
    *(uint8_t*)0x7fff001ff225 = t454;
    *(uint8_t*)0x7fff001ff224 = t455;
    *(uint8_t*)0x7fff001ff223 = t405;
    *(uint8_t*)0x7fff001ff222 = t406;
    *(uint8_t*)0x7fff001ff221 = t407;
    *(uint64_t*)0x7fff001ff220 = v10314;

    // 0x1410854aa: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001ff2d0 = v10329;

    // 0x1410854b9: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x0;
    *(uint8_t*)0x7fff001ff244 = 0x0;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x0;
    *(uint8_t*)0x7fff001ff241 = 0x0;
    *(uint64_t*)0x7fff001ff240 = v10342;

    // 0x1410854c8: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x1;
    *(uint8_t*)0x7fff001ff2b3 = 0x40;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x3d;
    *(uint64_t*)0x7fff001ff2b0 = v10355;

    // 0x1410854d7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001ff350 = v10368;

    // 0x1410854e3: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint64_t*)0x7fff001ff2a0 = v10381;

    // 0x1410854f2: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001ff237 = t456;
    *(uint8_t*)0x7fff001ff236 = t457;
    *(uint8_t*)0x7fff001ff235 = t458;
    *(uint8_t*)0x7fff001ff234 = t459;
    *(uint8_t*)0x7fff001ff233 = t460;
    *(uint8_t*)0x7fff001ff232 = t461;
    *(uint8_t*)0x7fff001ff231 = t462;
    *(uint64_t*)0x7fff001ff230 = v10394;

    // 0x141085501: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint64_t*)0x7fff001ff298 = v10407;

    // 0x141085510: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint64_t*)0x7fff001ff290 = v10420;

    // 0x14108551f: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001ff2c7 = 0x0;
    *(uint8_t*)0x7fff001ff2c6 = 0x0;
    *(uint8_t*)0x7fff001ff2c5 = 0x0;
    *(uint8_t*)0x7fff001ff2c4 = 0x0;
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint64_t*)0x7fff001ff2c0 = v10433;

    // 0x14108552e: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001ff2bf = t463;
    *(uint8_t*)0x7fff001ff2be = t464;
    *(uint8_t*)0x7fff001ff2bd = t465;
    *(uint8_t*)0x7fff001ff2bc = t466;
    *(uint8_t*)0x7fff001ff2bb = t467;
    *(uint8_t*)0x7fff001ff2ba = t468;
    *(uint8_t*)0x7fff001ff2b9 = t469;
    *(uint64_t*)0x7fff001ff2b8 = v10446;

    // 0x14108553d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint64_t*)0x7fff001ff228 = v10459;

    // 0x14108554e: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff27f = t456;
    *(uint8_t*)0x7fff001ff27e = t457;
    *(uint8_t*)0x7fff001ff27d = t458;
    *(uint8_t*)0x7fff001ff27c = t459;
    *(uint8_t*)0x7fff001ff27b = t460;
    *(uint8_t*)0x7fff001ff27a = t461;
    *(uint8_t*)0x7fff001ff279 = t462;
    *(uint64_t*)0x7fff001ff278 = v10394;

    // 0x141085586: mov qword ptr [rdx + rcx], rbx
    *(uint64_t*)0x7fff001ff278 = v10329;

    // 0x1410855be: mov qword ptr [rdx + rcx], r8
    *(uint64_t*)0x7fff001ff278 = v10381;

    // 0x1410855f6: mov qword ptr [rdx + rcx], rax
    *(uint64_t*)0x7fff001ff278 = v10327;

    // 0x14108562e: mov qword ptr [rcx + rax], r15
    *(uint64_t*)0x7fff001ff278 = v10342;

    // 0x14108565c: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001ff2e8 = v10774;

    // 0x141085660: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x7f;
    *(uint8_t*)0x7fff001ff23c = 0xff;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x1f;
    *(uint8_t*)0x7fff001ff239 = 0xf3;
    *(uint64_t*)0x7fff001ff238 = v10021;

    // 0x141085691: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001ff2d8 = v10845;

    // 0x1410856bf: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001ff2f8 = v10286;

    // 0x1410856c9: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001ff328 = v10918;

    // 0x1410856ea: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001ff2e0 = v10948;

    // 0x1410856fb: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x7f;
    *(uint8_t*)0x7fff001ff2ac = 0xff;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x1f;
    *(uint8_t*)0x7fff001ff2a9 = 0xf0;
    *(uint64_t*)0x7fff001ff2a8 = v10152;

    // 0x141085705: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001ff310 = v10990;

    // 0x141085723: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001ff330 = v11020;

    // 0x14108575b: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001ff31f = 0x7;
    *(uint8_t*)0x7fff001ff31e = 0x54;
    *(uint8_t*)0x7fff001ff31d = 0x85;
    *(uint8_t*)0x7fff001ff31c = 0xea;
    *(uint8_t*)0x7fff001ff31b = 0xd3;
    *(uint8_t*)0x7fff001ff31a = 0x59;
    *(uint8_t*)0x7fff001ff319 = 0x8e;
    *(uint64_t*)0x7fff001ff318 = v10269;

    // 0x141085783: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001ff320 = v11144;

    // 0x14108578f: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001ff300 = v11163;

    // 0x1410857a0: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x3efbd7a1cf5b3f70;

    // 0x1410857a7: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001ff340 = v11199;

    // 0x1410857eb: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001ff308 = v11284;

    // 0x141085804: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001ff2f0 = v11312;

    // 0x141085829: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001ff348 = v11358;

    // 0x141085872: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14108587a: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141085895: mov qword ptr [rdx + r12], r15
    *(uint64_t*)0x7fff001ff278 = v11499;

    // 0x1410858f0: cmp qword ptr [rbp - 0x70], rdi
    *(bytes<0>*)<sym> = v11312;

    // 0x1410858fb: cmp rdi, r14
    *(bytes<0>*)<sym> = v11646;

    // 0x141085904: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141085910: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141085920: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14108593e: mov qword ptr [r8 + r10], r9
    *(uint64_t*)0x7fff001ff278 = v11745;

    // 0x141085946: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141085976: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001ff2f7 = 0x28;
    *(uint8_t*)0x7fff001ff2f6 = 0x3a;
    *(uint8_t*)0x7fff001ff2f5 = 0xe8;
    *(uint8_t*)0x7fff001ff2f4 = 0x98;
    *(uint8_t*)0x7fff001ff2f3 = 0x89;
    *(uint8_t*)0x7fff001ff2f2 = 0x16;
    *(uint8_t*)0x7fff001ff2f1 = 0xfe;
    *(uint64_t*)0x7fff001ff2f0 = v11848;

    // 0x1410859e7: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001ff2df = 0xff;
    *(uint8_t*)0x7fff001ff2de = 0xff;
    *(uint8_t*)0x7fff001ff2dd = 0xff;
    *(uint8_t*)0x7fff001ff2dc = 0xfe;
    *(uint8_t*)0x7fff001ff2db = 0xbf;
    *(uint8_t*)0x7fff001ff2da = 0xff;
    *(uint8_t*)0x7fff001ff2d9 = 0xc2;
    *(uint64_t*)0x7fff001ff2d8 = v11958;

    // 0x1410859f1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001ff2e7 = 0x8;
    *(uint8_t*)0x7fff001ff2e6 = 0x20;
    *(uint8_t*)0x7fff001ff2e5 = 0x39;
    *(uint8_t*)0x7fff001ff2e4 = 0xc;
    *(uint8_t*)0x7fff001ff2e3 = 0x5e;
    *(uint8_t*)0x7fff001ff2e2 = 0xe;
    *(uint8_t*)0x7fff001ff2e1 = 0x73;
    *(uint64_t*)0x7fff001ff2e0 = v11977;

    // 0x1410859f8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001ff2ef = 0xf7;
    *(uint8_t*)0x7fff001ff2ee = 0xdf;
    *(uint8_t*)0x7fff001ff2ed = 0xc6;
    *(uint8_t*)0x7fff001ff2ec = 0xf2;
    *(uint8_t*)0x7fff001ff2eb = 0x61;
    *(uint8_t*)0x7fff001ff2ea = 0xf1;
    *(uint8_t*)0x7fff001ff2e9 = 0x4e;
    *(uint64_t*)0x7fff001ff2e8 = v11947;

    // 0x141085afe: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001ff2ff = 0x62;
    *(uint8_t*)0x7fff001ff2fe = 0xf2;
    *(uint8_t*)0x7fff001ff2fd = 0xf2;
    *(uint8_t*)0x7fff001ff2fc = 0xbb;
    *(uint8_t*)0x7fff001ff2fb = 0x18;
    *(uint8_t*)0x7fff001ff2fa = 0xe8;
    *(uint8_t*)0x7fff001ff2f9 = 0x3c;
    *(uint64_t*)0x7fff001ff2f8 = v12286;

    // 0x141085b44: mov qword ptr [rcx + r11], r10
    *(uint64_t*)0x7fff001ff278 = v12365;

    // 0x141085b5f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7f3f575f71cfc0ad;

    // 0x141085c04: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001ff34f = t470;
    *(uint8_t*)0x7fff001ff34e = t471;
    *(uint8_t*)0x7fff001ff34d = t472;
    *(uint8_t*)0x7fff001ff34c = t473;
    *(uint8_t*)0x7fff001ff34b = t474;
    *(uint8_t*)0x7fff001ff34a = t475;
    *(uint8_t*)0x7fff001ff349 = t476;
    *(uint64_t*)0x7fff001ff348 = v12581;

    // 0x141085c24: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001ff328 = v12635;

    // 0x141085c55: mov qword ptr [r9 + r12], rcx
    *(uint64_t*)0x7fff001ff278 = v12688;

    // 0x141085c61: mov qword ptr [r9 + rcx], r14
    *(uint8_t*)0x7fff001ff27f = 0xa3;
    *(uint8_t*)0x7fff001ff27e = 0x33;
    *(uint8_t*)0x7fff001ff27d = 0x71;
    *(uint8_t*)0x7fff001ff27c = 0xb4;
    *(uint8_t*)0x7fff001ff27b = 0x27;
    *(uint8_t*)0x7fff001ff27a = 0xd3;
    *(uint8_t*)0x7fff001ff279 = 0x35;
    *(uint64_t*)0x7fff001ff278 = v11925;

    // 0x141085c7c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001ff24f = t477;
    *(uint8_t*)0x7fff001ff24e = t478;
    *(uint8_t*)0x7fff001ff24d = t479;
    *(uint8_t*)0x7fff001ff24c = t480;
    *(uint8_t*)0x7fff001ff24b = t481;
    *(uint8_t*)0x7fff001ff24a = t482;
    *(uint8_t*)0x7fff001ff249 = t483;
    *(uint64_t*)0x7fff001ff248 = v12738;

    // 0x141085d42: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001ff337 = 0x0;
    *(uint8_t*)0x7fff001ff336 = 0x0;
    *(uint8_t*)0x7fff001ff335 = 0x0;
    *(uint8_t*)0x7fff001ff334 = 0x0;
    *(uint8_t*)0x7fff001ff333 = 0x0;
    *(uint8_t*)0x7fff001ff332 = 0x0;
    *(uint8_t*)0x7fff001ff331 = 0x0;
    *(uint64_t*)0x7fff001ff330 = v12970;

    // 0x141085d61: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001ff30f = 0xee;
    *(uint8_t*)0x7fff001ff30e = 0x5d;
    *(uint8_t*)0x7fff001ff30d = 0x7f;
    *(uint8_t*)0x7fff001ff30c = 0xf5;
    *(uint8_t*)0x7fff001ff30b = 0x9f;
    *(uint8_t*)0x7fff001ff30a = 0xda;
    *(uint8_t*)0x7fff001ff309 = 0xff;
    *(uint64_t*)0x7fff001ff308 = v13010;

    // 0x141085d72: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001ff257 = 0xa3;
    *(uint8_t*)0x7fff001ff256 = 0x33;
    *(uint8_t*)0x7fff001ff255 = 0x71;
    *(uint8_t*)0x7fff001ff254 = 0xb4;
    *(uint8_t*)0x7fff001ff253 = 0x27;
    *(uint8_t*)0x7fff001ff252 = 0xd3;
    *(uint8_t*)0x7fff001ff251 = 0x35;
    *(uint64_t*)0x7fff001ff250 = v12825;

    // 0x141085db0: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001ff317 = 0x5c;
    *(uint8_t*)0x7fff001ff316 = 0xcd;
    *(uint8_t*)0x7fff001ff315 = 0xfc;
    *(uint8_t*)0x7fff001ff314 = 0xcc;
    *(uint8_t*)0x7fff001ff313 = 0x54;
    *(uint8_t*)0x7fff001ff312 = 0xb8;
    *(uint8_t*)0x7fff001ff311 = 0x94;
    *(uint64_t*)0x7fff001ff310 = v13110;

    // 0x141085dc5: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001ff33f = 0x0;
    *(uint8_t*)0x7fff001ff33e = 0x0;
    *(uint8_t*)0x7fff001ff33d = 0x0;
    *(uint8_t*)0x7fff001ff33c = 0x0;
    *(uint8_t*)0x7fff001ff33b = 0x0;
    *(uint8_t*)0x7fff001ff33a = 0x0;
    *(uint8_t*)0x7fff001ff339 = 0x0;
    *(uint64_t*)0x7fff001ff338 = v13134;

    // 0x141085df8: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001ff307 = 0x8a;
    *(uint8_t*)0x7fff001ff306 = 0x60;
    *(uint8_t*)0x7fff001ff305 = 0x48;
    *(uint8_t*)0x7fff001ff304 = 0x93;
    *(uint8_t*)0x7fff001ff303 = 0xdb;
    *(uint8_t*)0x7fff001ff302 = 0xcf;
    *(uint8_t*)0x7fff001ff301 = 0xbd;
    *(uint64_t*)0x7fff001ff300 = v13205;

    // 0x141085f11: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint64_t*)0x7fff001ff270 = v13532;

    // 0x141085f5b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001ff358 = v13620;

    // 0x141086049: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001ff327 = 0x0;
    *(uint8_t*)0x7fff001ff326 = 0x0;
    *(uint8_t*)0x7fff001ff325 = 0x0;
    *(uint8_t*)0x7fff001ff324 = 0x0;
    *(uint8_t*)0x7fff001ff323 = 0x0;
    *(uint8_t*)0x7fff001ff322 = 0x0;
    *(uint8_t*)0x7fff001ff321 = 0x0;
    *(uint64_t*)0x7fff001ff320 = v13904;

    // 0x141086097: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x21afd9c9c625cee7;

    // 0x1410860e0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001ff267 = 0x1c;
    *(uint8_t*)0x7fff001ff266 = 0xc1;
    *(uint8_t*)0x7fff001ff265 = 0xa3;
    *(uint8_t*)0x7fff001ff264 = 0x8;
    *(uint8_t*)0x7fff001ff263 = 0xf3;
    *(uint8_t*)0x7fff001ff262 = 0xd7;
    *(uint8_t*)0x7fff001ff261 = 0xd3;
    *(uint64_t*)0x7fff001ff260 = v14075;

    // 0x141086121: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint64_t*)0x7fff001ff258 = v14020;

    // 0x14108612b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001ff26f = 0xae;
    *(uint8_t*)0x7fff001ff26e = 0x58;
    *(uint8_t*)0x7fff001ff26d = 0x29;
    *(uint8_t*)0x7fff001ff26c = 0x2f;
    *(uint8_t*)0x7fff001ff26b = 0xf5;
    *(uint8_t*)0x7fff001ff26a = 0x9b;
    *(uint8_t*)0x7fff001ff269 = 0x5f;
    *(uint64_t*)0x7fff001ff268 = v14180;

    // 0x141086170: and eax, ebx
    *(bytes<0>*)<sym> = t484;

    // 0x141086184: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001ff32f = t485;
    *(uint8_t*)0x7fff001ff32e = t486;
    *(uint8_t*)0x7fff001ff32d = t487;
    *(uint8_t*)0x7fff001ff32c = t488;
    *(uint8_t*)0x7fff001ff32b = t489;
    *(uint8_t*)0x7fff001ff32a = t490;
    *(uint8_t*)0x7fff001ff329 = t491;
    *(uint64_t*)0x7fff001ff328 = v14269;

    // 0x1410861cd: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001ff34f = t492;
    *(uint8_t*)0x7fff001ff34e = t493;
    *(uint8_t*)0x7fff001ff34d = t494;
    *(uint8_t*)0x7fff001ff34c = t495;
    *(uint8_t*)0x7fff001ff34b = t496;
    *(uint8_t*)0x7fff001ff34a = t497;
    *(uint8_t*)0x7fff001ff349 = t498;
    *(uint64_t*)0x7fff001ff348 = v14387;

    // 0x1410861ed: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001ff2d7 = 0x0;
    *(uint8_t*)0x7fff001ff2d6 = 0x0;
    *(uint8_t*)0x7fff001ff2d5 = 0x0;
    *(uint8_t*)0x7fff001ff2d4 = 0x0;
    *(uint8_t*)0x7fff001ff2d3 = 0x0;
    *(uint8_t*)0x7fff001ff2d2 = 0x0;
    *(uint8_t*)0x7fff001ff2d1 = 0x0;
    *(uint64_t*)0x7fff001ff2d0 = v14418;

    // 0x1410861f4: mov ecx, edi
    *(bytes<0>*)<sym> = t499;

    // 0x14108622c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001ff347 = 0x0;
    *(uint8_t*)0x7fff001ff346 = 0x0;
    *(uint8_t*)0x7fff001ff345 = 0x0;
    *(uint8_t*)0x7fff001ff344 = 0x0;
    *(uint8_t*)0x7fff001ff343 = 0x0;
    *(uint8_t*)0x7fff001ff342 = 0x0;
    *(uint8_t*)0x7fff001ff341 = 0x0;
    *(uint64_t*)0x7fff001ff340 = v14500;

    // 0x1410862e8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001ff2cf = 0x0;
    *(uint8_t*)0x7fff001ff2ce = 0x0;
    *(uint8_t*)0x7fff001ff2cd = 0x0;
    *(uint8_t*)0x7fff001ff2cc = 0x1;
    *(uint8_t*)0x7fff001ff2cb = 0x0;
    *(uint8_t*)0x7fff001ff2ca = 0x1f;
    *(uint8_t*)0x7fff001ff2c9 = 0xf0;
    *(uint64_t*)0x7fff001ff2c8 = v14695;

    // 0x141086307: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1001ff000;

    // 0x141086378: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001ff35f = 0x0;
    *(uint8_t*)0x7fff001ff35e = 0x0;
    *(uint8_t*)0x7fff001ff35d = 0x0;
    *(uint8_t*)0x7fff001ff35c = 0x0;
    *(uint8_t*)0x7fff001ff35b = 0x0;
    *(uint8_t*)0x7fff001ff35a = 0x0;
    *(uint8_t*)0x7fff001ff359 = 0x0;
    *(uint64_t*)0x7fff001ff358 = v14262;

    // 0x1410863d9: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001ff357 = 0x0;
    *(uint8_t*)0x7fff001ff356 = 0x0;
    *(uint8_t*)0x7fff001ff355 = 0x0;
    *(uint8_t*)0x7fff001ff354 = 0x0;
    *(uint8_t*)0x7fff001ff353 = 0x0;
    *(uint8_t*)0x7fff001ff352 = 0x0;
    *(uint8_t*)0x7fff001ff351 = 0x0;
    *(uint64_t*)0x7fff001ff350 = v14992;

    // 0x14108647c: cmp r11, qword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x6d2aae08;

    // 0x1410864e1: mov qword ptr [rax], r13
    *(uint8_t*)0x7fff001ff37f = 0xae;
    *(uint8_t*)0x7fff001ff37e = 0x58;
    *(uint8_t*)0x7fff001ff37d = 0x29;
    *(uint8_t*)0x7fff001ff37c = 0x2f;
    *(uint8_t*)0x7fff001ff37b = 0xf5;
    *(uint8_t*)0x7fff001ff37a = 0x9b;
    *(uint8_t*)0x7fff001ff379 = 0x5f;
    *(uint64_t*)0x7fff001ff378 = v15292;

    // 0x1410864e8: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001ff387 = t500;
    *(uint8_t*)0x7fff001ff386 = t501;
    *(uint8_t*)0x7fff001ff385 = t502;
    *(uint8_t*)0x7fff001ff384 = t503;
    *(uint8_t*)0x7fff001ff383 = t504;
    *(uint8_t*)0x7fff001ff382 = t505;
    *(uint8_t*)0x7fff001ff381 = t506;
    *(uint64_t*)0x7fff001ff380 = v15305;

    // 0x1410864f3: mov qword ptr [rax + 0x50], r9
    *(uint8_t*)0x7fff001ff3cf = 0x0;
    *(uint8_t*)0x7fff001ff3ce = 0x0;
    *(uint8_t*)0x7fff001ff3cd = 0x0;
    *(uint8_t*)0x7fff001ff3cc = 0x0;
    *(uint8_t*)0x7fff001ff3cb = 0x0;
    *(uint8_t*)0x7fff001ff3ca = 0x0;
    *(uint8_t*)0x7fff001ff3c9 = 0x0;
    *(uint64_t*)0x7fff001ff3c8 = v15318;

    // 0x1410864f7: mov qword ptr [rax + 0x88], rsi
    *(uint8_t*)0x7fff001ff407 = 0x0;
    *(uint8_t*)0x7fff001ff406 = 0x0;
    *(uint8_t*)0x7fff001ff405 = 0x0;
    *(uint8_t*)0x7fff001ff404 = 0x0;
    *(uint8_t*)0x7fff001ff403 = 0x0;
    *(uint8_t*)0x7fff001ff402 = 0x0;
    *(uint8_t*)0x7fff001ff401 = 0x0;
    *(uint64_t*)0x7fff001ff400 = v14530;

    // 0x1410864fe: mov qword ptr [rax + 0xa8], rcx
    *(uint8_t*)0x7fff001ff427 = 0x0;
    *(uint8_t*)0x7fff001ff426 = 0x0;
    *(uint8_t*)0x7fff001ff425 = 0x7f;
    *(uint8_t*)0x7fff001ff424 = 0xff;
    *(uint8_t*)0x7fff001ff423 = 0x0;
    *(uint8_t*)0x7fff001ff422 = 0x1f;
    *(uint8_t*)0x7fff001ff421 = 0xf0;
    *(uint64_t*)0x7fff001ff420 = v14827;

    // 0x141086505: mov qword ptr [rax + 0xf0], rbx
    *(uint8_t*)0x7fff001ff46f = t507;
    *(uint8_t*)0x7fff001ff46e = t508;
    *(uint8_t*)0x7fff001ff46d = t509;
    *(uint8_t*)0x7fff001ff46c = t510;
    *(uint8_t*)0x7fff001ff46b = t511;
    *(uint8_t*)0x7fff001ff46a = t512;
    *(uint8_t*)0x7fff001ff469 = t513;
    *(uint64_t*)0x7fff001ff468 = v14972;

    // 0x141086510: mov qword ptr [rax + 0xf8], rcx
    *(uint8_t*)0x7fff001ff477 = 0x0;
    *(uint8_t*)0x7fff001ff476 = 0x0;
    *(uint8_t*)0x7fff001ff475 = 0x0;
    *(uint8_t*)0x7fff001ff474 = 0x0;
    *(uint8_t*)0x7fff001ff473 = 0x0;
    *(uint8_t*)0x7fff001ff472 = 0x0;
    *(uint8_t*)0x7fff001ff471 = 0x0;
    *(uint64_t*)0x7fff001ff470 = v15364;

    // 0x141086517: mov qword ptr [rax + 0x100], r12
    *(uint8_t*)0x7fff001ff47f = 0x0;
    *(uint8_t*)0x7fff001ff47e = 0x0;
    *(uint8_t*)0x7fff001ff47d = 0x0;
    *(uint8_t*)0x7fff001ff47c = 0x0;
    *(uint8_t*)0x7fff001ff47b = 0x0;
    *(uint8_t*)0x7fff001ff47a = 0x0;
    *(uint8_t*)0x7fff001ff479 = 0x0;
    *(uint64_t*)0x7fff001ff478 = v15079;

    // 0x14108651e: mov qword ptr [rax + 0x120], rdx
    *(uint8_t*)0x7fff001ff49f = 0x0;
    *(uint8_t*)0x7fff001ff49e = 0x0;
    *(uint8_t*)0x7fff001ff49d = 0x0;
    *(uint8_t*)0x7fff001ff49c = 0x0;
    *(uint8_t*)0x7fff001ff49b = 0x0;
    *(uint8_t*)0x7fff001ff49a = 0x0;
    *(uint8_t*)0x7fff001ff499 = 0x0;
    *(uint64_t*)0x7fff001ff498 = v15261;

    // 0x14108653b: and ecx, eax
    *(bytes<0>*)<sym> = t514;

    // 0x141086547: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001ff4cf = t515;
    *(uint8_t*)0x7fff001ff4ce = t516;
    *(uint8_t*)0x7fff001ff4cd = t517;
    *(uint8_t*)0x7fff001ff4cc = t518;
    *(uint8_t*)0x7fff001ff4cb = t519;
    *(uint8_t*)0x7fff001ff4ca = t520;
    *(uint8_t*)0x7fff001ff4c9 = t521;
    *(uint64_t*)0x7fff001ff4c8 = v15435;

    // 0x141086593: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001ff4d7 = 0x0;
    *(uint8_t*)0x7fff001ff4d6 = 0x0;
    *(uint8_t*)0x7fff001ff4d5 = 0x0;
    *(uint8_t*)0x7fff001ff4d4 = 0x0;
    *(uint8_t*)0x7fff001ff4d3 = 0x0;
    *(uint8_t*)0x7fff001ff4d2 = 0x0;
    *(uint8_t*)0x7fff001ff4d1 = 0x0;
    *(uint64_t*)0x7fff001ff4d0 = v15528;

    // 0x1410865eb: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff517 = 0x62;
    *(uint8_t*)0x7fff001ff516 = 0xf2;
    *(uint8_t*)0x7fff001ff515 = 0xf2;
    *(uint8_t*)0x7fff001ff514 = 0xbb;
    *(uint8_t*)0x7fff001ff513 = 0x18;
    *(uint8_t*)0x7fff001ff512 = 0xe8;
    *(uint8_t*)0x7fff001ff511 = 0x3c;
    *(uint64_t*)0x7fff001ff510 = v15628;

    // 0x141086647: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff51f = 0x0;
    *(uint8_t*)0x7fff001ff51e = 0x0;
    *(uint8_t*)0x7fff001ff51d = 0x0;
    *(uint8_t*)0x7fff001ff51c = 0x1;
    *(uint8_t*)0x7fff001ff51b = 0x40;
    *(uint8_t*)0x7fff001ff51a = 0x46;
    *(uint8_t*)0x7fff001ff519 = 0xbf;
    *(uint64_t*)0x7fff001ff518 = v15719;

    // 0x141086663: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001ff527 = 0xd9;
    *(uint8_t*)0x7fff001ff526 = 0xac;
    *(uint8_t*)0x7fff001ff525 = 0xa2;
    *(uint8_t*)0x7fff001ff524 = 0x80;
    *(uint8_t*)0x7fff001ff523 = 0x8c;
    *(uint8_t*)0x7fff001ff522 = 0x74;
    *(uint8_t*)0x7fff001ff521 = 0x3f;
    *(uint64_t*)0x7fff001ff520 = v15748;

    // 0x140394200: call 0x14038d18e
    *(uint8_t*)0x7fff001ff377 = 0x0;
    *(uint8_t*)0x7fff001ff376 = 0x0;
    *(uint8_t*)0x7fff001ff375 = 0x0;
    *(uint8_t*)0x7fff001ff374 = 0x1;
    *(uint8_t*)0x7fff001ff373 = 0x40;
    *(uint8_t*)0x7fff001ff372 = 0x39;
    *(uint8_t*)0x7fff001ff371 = 0x42;
    *(uint64_t*)0x7fff001ff370 = 0x140394205;
```
