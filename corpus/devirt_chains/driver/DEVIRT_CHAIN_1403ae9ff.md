# Devirtualized pseudocode — chain driver_1403ae9ff

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ae9ff` |
| seed | `0x1f5c34e981200144` |
| insns_emulated | `3369` |
| expected_insns | `940` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe25d2dedf7f30c90` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 914 |
| raw mem_writes | 5858 |
| stmts after lifting | 2176 |
| constant-only writes before fold | 1068 |
| constant-only writes after fold  | 1068 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 537 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0xdfddb17051847b98
   rcx = 0xfe73c7bb0288b729
   rdx = 0xe25d2dedf7f2fa48
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xe25d2dedf7f30c92
```

## CSE common sub-expressions

```
    t1 = (v3668 ^ v3666)
    t2 = (v3672 * v3666)
    t3 = (v3683 >> 0x3c)
    t4 = (v3692 >> 0x20)
    t5 = (v3694 >> (zext<64>(extract<7:0>(v3685)) & 0x3f))
    t6 = (v3710 ^ v3708)
    t7 = (v3712 * v3708)
    t8 = (v3723 >> 0x3c)
    t9 = (v3732 >> 0x20)
   t10 = (v3734 >> (zext<64>(extract<7:0>(v3725)) & 0x3f))
   t11 = (v3701 ^ v3679)
   t12 = (v3748 * v3666)
   t13 = (v3741 ^ v3719)
   t14 = (v3759 * v3708)
   t15 = (v3772 ^ v3770)
   t16 = (v3774 * v3770)
   t17 = (v3785 >> 0x3c)
   t18 = (v3794 >> 0x20)
   t19 = (v3796 >> (zext<64>(extract<7:0>(v3787)) & 0x3f))
   t20 = (v3803 ^ v3781)
   t21 = (v3810 * v3770)
   t22 = (v3817 ^ v3755)
   t23 = (v3830 ^ v3828)
   t24 = (v3843 * v3828)
   t25 = (v3854 >> 0x3c)
   t26 = (v3863 >> 0x20)
   t27 = (v3865 >> (zext<64>(extract<7:0>(v3856)) & 0x3f))
   t28 = (v3879 ^ v3821)
   t29 = (v3872 ^ v3850)
   t30 = (v3888 * v3828)
   t31 = (v3895 ^ v3755)
   t32 = (v3906 ^ v3899)
   t33 = (v3766 ^ v3755)
   t34 = (v3933 + v3915)
   t35 = (v3908 | v3881)
   t36 = concat(0x0, ((v3955 == 1) ? 0x1 : 0x0))
   t37 = (v3961 ^ v3959)
   t38 = (v3963 * v3959)
   t39 = (v3974 >> 0x3c)
   t40 = (v3983 >> 0x20)
   t41 = (v3985 >> (zext<64>(extract<7:0>(v3976)) & 0x3f))
   t42 = (v3992 ^ v3970)
   t43 = (v3999 * v3959)
   t44 = (v4006 ^ v3755)
   t45 = concat(0x0, ((v4032 == 1) ? 0x1 : 0x0))
   t46 = (v4055 ^ v4053)
   t47 = (v4059 * v4053)
   t48 = (v4070 >> 0x3c)
   t49 = (v4079 >> 0x20)
   t50 = (v4081 >> (zext<64>(extract<7:0>(v4072)) & 0x3f))
   t51 = zext<?>(v4095)
   t52 = (v4088 ^ v4066)
   t53 = (v4116 * v4053)
   t54 = (v4129 ^ v4127)
   t55 = (v4131 * v4127)
   t56 = (v4142 >> 0x3c)
   t57 = (v4151 >> 0x20)
   t58 = (v4153 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
   t59 = (v4160 ^ v4138)
   t60 = (v4167 * v4127)
   t61 = (v4174 ^ v4123)
   t62 = (v4185 ^ v4178)
   t63 = (v4196 ^ v4194)
   t64 = (v4198 * v4194)
   t65 = (v4209 >> 0x3c)
   t66 = (v4218 >> 0x20)
   t67 = (v4220 >> (zext<64>(extract<7:0>(v4211)) & 0x3f))
   t68 = (v4227 ^ v4205)
   t69 = (v4234 * v4194)
   t70 = (v4241 ^ v4123)
   t71 = (v4254 ^ v4252)
   t72 = (v4269 * v4252)
   t73 = (v4280 >> 0x3c)
   t74 = (v4289 >> 0x20)
   t75 = (v4291 >> (zext<64>(extract<7:0>(v4282)) & 0x3f))
   t76 = (v4305 ^ v4245)
   t77 = (v4307 | v4187)
   t78 = (v4298 ^ v4276)
   t79 = (v4321 * v4252)
   t80 = (v4328 ^ v4123)
   t81 = (v4339 ^ v4332)
   t82 = (v3935 * v4103)
   t83 = (v4372 - v4348)
   t84 = (v4341 | v4314)
   t85 = concat(0x0, ((v4398 == 1) ? 0x1 : 0x0))
   t86 = (v4406 ^ v4404)
   t87 = (v4408 * v4404)
   t88 = (v4419 >> 0x3c)
   t89 = (v4428 >> 0x20)
   t90 = (v4430 >> (zext<64>(extract<7:0>(v4421)) & 0x3f))
   t91 = zext<?>(v4444)
   t92 = (v4437 ^ v4415)
   t93 = (v4463 * v4404)
   t94 = (v4470 ^ v4123)
   t95 = (v4382 + v4348)
   t96 = (v4500 - v4492)
   t97 = (v4510 + v4502)
   t98 = (v4512 * v4445)
   t99 = (v4520 + v4492)
  t100 = (v4826 - v4524)
  t101 = (v4953 - v4524)
  t102 = (v4955 - v4849)
  t103 = (v4971 + v4963)
  t104 = (v5185 + v4524)
  t105 = (v5195 - v5187)
  t106 = (v5560 - v4524)
  t107 = (v5578 - v4849)
  t108 = (v5610 + v5602)
  t109 = (v5187 + v5317)
  t110 = (v5636 + v5628)
  t111 = -(v5699)
  t112 = (v5709 + v5699)
  t113 = (v5721 & v5723)
  t114 = (v5725 + v5725)
  t115 = (v5740 + v5723)
  t116 = (v5742 - v5732)
  t117 = (v5762 - v5713)
  t118 = (v5774 * v5764)
  t119 = (v5791 & v5793)
  t120 = (v5750 & v5793)
  t121 = (v5809 >> 0x26)
  t122 = (v5723 >> 0x25)
  t123 = zext<?>(v5825)
  t124 = zext<?>(v5841)
  t125 = (v5752 & v5793)
  t126 = zext<?>(v5865)
  t127 = zext<?>(v5891)
  t128 = (v5892 << 0x26)
  t129 = (v5850 - v5713)
  t130 = (v5907 + v5900)
  t131 = (v5923 * v5760)
  t132 = (v5915 - v5776)
  t133 = (v5925 - v5713)
  t134 = (v5952 - v5776)
  t135 = (v5960 - v5948)
  t136 = (v5948 + v5776)
  t137 = (v5764 - v5976)
  t138 = (v5976 + v5713)
  t139 = (v6034 - v6036)
  t140 = (v6108 | v6068)
  t141 = (v6133 * v6115)
  t142 = (v6135 + v6036)
  t143 = (v6194 >> 0x26)
  t144 = zext<?>(v6203)
  t145 = (v6212 & v5793)
  t146 = (v6245 & v5793)
  t147 = (v6285 << 0x26)
  t148 = (v6293 | v6247)
  t149 = (v6307 * v6300)
  t150 = (v6313 * v6300)
  t151 = (v6315 + v4538)
  t152 = (v6343 + v6309)
  t153 = zext<?>(v6372)
  t154 = zext<?>(v6380)
  t155 = zext<?>(v6404)
  t156 = (v6437 >> 0x19)
  t157 = zext<?>(v6446)
  t158 = zext<?>(v6449)
  t159 = concat(0x0, (((~(v6466) & ~(v6470)) == 1) ? 0x1 : 0x0))
  t160 = concat(0x0, (((~(v6483) & ~(v6487)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v6491)
  t162 = zext<?>(v6502)
  t163 = zext<?>(v6510)
  t164 = zext<?>(v6519)
  t165 = zext<?>(v6528)
  t166 = (v6520 << 0x19)
  t167 = (v6370 >> 0x32)
  t168 = zext<?>(v6566)
  t169 = concat(0x0, (((~(v6583) & ~(v6587)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v6591)
  t171 = concat(0x0, ((v6612 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v6616)
  t173 = zext<?>(v6624)
  t174 = concat(0x0, (((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v6703)
  t176 = zext<?>(v6712)
  t177 = concat(0x0, ((v6733 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v6737)
  t179 = zext<?>(v6745)
  t180 = zext<?>(v6753)
  t181 = zext<?>(v6762)
  t182 = zext<?>(v6771)
  t183 = zext<?>(v6780)
  t184 = (v6789 & v6543)
  t185 = (v6781 << 0x32)
  t186 = (v6791 | v6798)
  t187 = (v6068 | v6812)
  t188 = (v6821 * v6823)
  t189 = (v6823 - v6805)
  t190 = (v6814 * v6829)
  t191 = (v6825 - v6805)
  t192 = (v6805 + v6837)
  t193 = (v6841 - v6837)
  t194 = (v6829 - v6837)
  t195 = (v6924 - v6922)
  t196 = (v6934 + v6926)
  t197 = (v6936 * v6812)
  t198 = (v6946 + v6922)
  t199 = (v6958 - v6950)
  t200 = (v6968 + v6960)
  t201 = (v6978 * v6980)
  t202 = (v6986 + v6982)
  t203 = (v6982 - v6998)
  t204 = (v7021 + v7013)
  t205 = (v7023 * v6944)
  t206 = (v7013 - v7031)
  t207 = (v7056 + v7048)
  t208 = (v6980 * v7098)
  t209 = (v7048 - v7066)
  t210 = (v7098 + v7104)
  t211 = (v7126 - v7124)
  t212 = (v7148 + v7140)
  t213 = (v7176 | v7046)
  t214 = (v7196 * v7183)
  t215 = (v7204 + v7194)
  t216 = (v7231 * v7239)
  t217 = (v7270 * v7239)
  t218 = -(v7303)
  t219 = (v7313 + v7303)
  t220 = (v7325 - v7317)
  t221 = (v7335 * v7327)
  t222 = (v7266 - v7317)
  t223 = (v7341 - v7337)
  t224 = (v7317 + v7337)
  t225 = (v7327 - v7337)
  t226 = (v7361 + v7357)
  t227 = (v7369 - v7357)
  t228 = (v7416 - v6950)
  t229 = (v7442 + v7434)
  t230 = (v7124 + v5317)
  t231 = (v7468 + v7460)
  t232 = (v7511 + v7503)
  t233 = (v7100 + v2875)
  t234 = (v7525 + v6998)
  t235 = (v7533 + v7031)
  t236 = (v7541 + v7066)
  t237 = (v7581 + v7573)
  t238 = (v7583 + v5680)
  t239 = (v7741 * v7739)
  t240 = (v7747 >> 0x20)
  t241 = (v7756 >> 0x3c)
  t242 = (v7749 >> (zext<64>(extract<7:0>(v7758)) & 0x3f))
  t243 = (v7765 ^ v7743)
  t244 = (v7772 * v7739)
  t245 = (v7779 ^ v7737)
  t246 = concat(extract<63:8>(v7677), 0x0)
  t247 = (v7794 * v7783)
  t248 = (v7800 ^ v7737)
  t249 = (v7802 ^ v7796)
  t250 = (v7816 * v7783)
  t251 = (v7822 - v7818)
  t252 = extract<63:56>(v2048)
  t253 = extract<55:48>(v2048)
  t254 = extract<47:40>(v2048)
  t255 = extract<39:32>(v2048)
  t256 = extract<31:24>(v2048)
  t257 = extract<23:16>(v2048)
  t258 = extract<15:8>(v2048)
  t259 = extract<63:56>(v2050)
  t260 = extract<55:48>(v2050)
  t261 = extract<47:40>(v2050)
  t262 = extract<39:32>(v2050)
  t263 = extract<31:24>(v2050)
  t264 = extract<23:16>(v2050)
  t265 = extract<15:8>(v2050)
  t266 = extract<63:56>(v2054)
  t267 = extract<55:48>(v2054)
  t268 = extract<47:40>(v2054)
  t269 = extract<39:32>(v2054)
  t270 = extract<31:24>(v2054)
  t271 = extract<23:16>(v2054)
  t272 = extract<15:8>(v2054)
  t273 = extract<63:56>(v2058)
  t274 = extract<55:48>(v2058)
  t275 = extract<47:40>(v2058)
  t276 = extract<39:32>(v2058)
  t277 = extract<31:24>(v2058)
  t278 = extract<23:16>(v2058)
  t279 = extract<15:8>(v2058)
  t280 = extract<63:56>(v2056)
  t281 = extract<55:48>(v2056)
  t282 = extract<47:40>(v2056)
  t283 = extract<39:32>(v2056)
  t284 = extract<31:24>(v2056)
  t285 = extract<23:16>(v2056)
  t286 = extract<15:8>(v2056)
  t287 = extract<63:56>(v2051)
  t288 = extract<55:48>(v2051)
  t289 = extract<47:40>(v2051)
  t290 = extract<39:32>(v2051)
  t291 = extract<31:24>(v2051)
  t292 = extract<23:16>(v2051)
  t293 = extract<15:8>(v2051)
  t294 = extract<63:56>(v2053)
  t295 = extract<55:48>(v2053)
  t296 = extract<47:40>(v2053)
  t297 = extract<39:32>(v2053)
  t298 = extract<31:24>(v2053)
  t299 = extract<23:16>(v2053)
  t300 = extract<15:8>(v2053)
  t301 = extract<63:56>(v2055)
  t302 = extract<55:48>(v2055)
  t303 = extract<47:40>(v2055)
  t304 = extract<39:32>(v2055)
  t305 = extract<31:24>(v2055)
  t306 = extract<23:16>(v2055)
  t307 = extract<15:8>(v2055)
  t308 = extract<63:56>(v2057)
  t309 = extract<55:48>(v2057)
  t310 = extract<47:40>(v2057)
  t311 = extract<39:32>(v2057)
  t312 = extract<31:24>(v2057)
  t313 = extract<23:16>(v2057)
  t314 = extract<15:8>(v2057)
  t315 = extract<63:56>(v2403)
  t316 = extract<55:48>(v2403)
  t317 = extract<47:40>(v2403)
  t318 = extract<39:32>(v2403)
  t319 = extract<31:24>(v2403)
  t320 = extract<23:16>(v2403)
  t321 = extract<15:8>(v2403)
  t322 = extract<63:56>(v2059)
  t323 = extract<55:48>(v2059)
  t324 = extract<47:40>(v2059)
  t325 = extract<39:32>(v2059)
  t326 = extract<31:24>(v2059)
  t327 = extract<23:16>(v2059)
  t328 = extract<15:8>(v2059)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v3670)
  t337 = extract<55:48>(v3670)
  t338 = extract<47:40>(v3670)
  t339 = extract<39:32>(v3670)
  t340 = extract<31:24>(v3670)
  t341 = extract<23:16>(v3670)
  t342 = extract<15:8>(v3670)
  t343 = extract<63:56>(v3915)
  t344 = extract<55:48>(v3915)
  t345 = extract<47:40>(v3915)
  t346 = extract<39:32>(v3915)
  t347 = extract<31:24>(v3915)
  t348 = extract<23:16>(v3915)
  t349 = extract<15:8>(v3915)
  t350 = (v4010 - v4017)
  t351 = (extract<31:0>(v4036) & extract<31:0>(v3957))
  t352 = extract<63:56>(v4096)
  t353 = extract<55:48>(v4096)
  t354 = extract<47:40>(v4096)
  t355 = extract<39:32>(v4096)
  t356 = extract<31:24>(v4095)
  t357 = extract<23:16>(v4095)
  t358 = extract<15:8>(v4095)
  t359 = extract<63:56>(v4057)
  t360 = extract<55:48>(v4057)
  t361 = extract<47:40>(v4057)
  t362 = extract<39:32>(v4057)
  t363 = extract<31:24>(v4057)
  t364 = extract<23:16>(v4057)
  t365 = extract<15:8>(v4057)
  t366 = (extract<31:0>(v4402) & 0x1)
  t367 = extract<63:56>(v4445)
  t368 = extract<55:48>(v4445)
  t369 = extract<47:40>(v4445)
  t370 = extract<39:32>(v4445)
  t371 = extract<31:24>(v4444)
  t372 = extract<23:16>(v4444)
  t373 = extract<15:8>(v4444)
  t374 = extract<63:56>(v4474)
  t375 = extract<55:48>(v4474)
  t376 = extract<47:40>(v4474)
  t377 = extract<39:32>(v4474)
  t378 = extract<31:24>(v4474)
  t379 = extract<23:16>(v4474)
  t380 = extract<15:8>(v4474)
  t381 = extract<63:56>(v5330)
  t382 = extract<55:48>(v5330)
  t383 = extract<47:40>(v5330)
  t384 = extract<39:32>(v5330)
  t385 = extract<31:24>(v5330)
  t386 = extract<23:16>(v5330)
  t387 = extract<15:8>(v5330)
  t388 = extract<63:56>(v5343)
  t389 = extract<55:48>(v5343)
  t390 = extract<47:40>(v5343)
  t391 = extract<39:32>(v5343)
  t392 = extract<31:24>(v5343)
  t393 = extract<23:16>(v5343)
  t394 = extract<15:8>(v5343)
  t395 = extract<63:56>(v5356)
  t396 = extract<55:48>(v5356)
  t397 = extract<47:40>(v5356)
  t398 = extract<39:32>(v5356)
  t399 = extract<31:24>(v5356)
  t400 = extract<23:16>(v5356)
  t401 = extract<15:8>(v5356)
  t402 = extract<63:56>(v5369)
  t403 = extract<55:48>(v5369)
  t404 = extract<47:40>(v5369)
  t405 = extract<39:32>(v5369)
  t406 = extract<31:24>(v5369)
  t407 = extract<23:16>(v5369)
  t408 = extract<15:8>(v5369)
  t409 = extract<63:56>(v5382)
  t410 = extract<55:48>(v5382)
  t411 = extract<47:40>(v5382)
  t412 = extract<39:32>(v5382)
  t413 = extract<31:24>(v5382)
  t414 = extract<23:16>(v5382)
  t415 = extract<15:8>(v5382)
  t416 = extract<63:56>(v5395)
  t417 = extract<55:48>(v5395)
  t418 = extract<47:40>(v5395)
  t419 = extract<39:32>(v5395)
  t420 = extract<31:24>(v5395)
  t421 = extract<23:16>(v5395)
  t422 = extract<15:8>(v5395)
  t423 = extract<63:56>(v5408)
  t424 = extract<55:48>(v5408)
  t425 = extract<47:40>(v5408)
  t426 = extract<39:32>(v5408)
  t427 = extract<31:24>(v5408)
  t428 = extract<23:16>(v5408)
  t429 = extract<15:8>(v5408)
  t430 = extract<63:56>(v5421)
  t431 = extract<55:48>(v5421)
  t432 = extract<47:40>(v5421)
  t433 = extract<39:32>(v5421)
  t434 = extract<31:24>(v5421)
  t435 = extract<23:16>(v5421)
  t436 = extract<15:8>(v5421)
  t437 = extract<63:56>(v5434)
  t438 = extract<55:48>(v5434)
  t439 = extract<47:40>(v5434)
  t440 = extract<39:32>(v5434)
  t441 = extract<31:24>(v5434)
  t442 = extract<23:16>(v5434)
  t443 = extract<15:8>(v5434)
  t444 = extract<63:56>(v5680)
  t445 = extract<55:48>(v5680)
  t446 = extract<47:40>(v5680)
  t447 = extract<39:32>(v5680)
  t448 = extract<31:24>(v5680)
  t449 = extract<23:16>(v5680)
  t450 = extract<15:8>(v5680)
  t451 = (extract<31:0>(v5818) & 0x37354fd)
  t452 = (v5802 - v5795)
  t453 = (extract<31:0>(v5811) + zext<?>(v5835))
  t454 = (v5802 - v5850)
  t455 = (v5841 - (v5825 + zext<?>(v5859)))
  t456 = (v5865 + 0x3b9aa7e)
  t457 = extract<63:56>(v6115)
  t458 = extract<55:48>(v6115)
  t459 = extract<47:40>(v6115)
  t460 = extract<39:32>(v6115)
  t461 = extract<31:24>(v6115)
  t462 = extract<23:16>(v6115)
  t463 = extract<15:8>(v6115)
  t464 = extract<63:56>(v6139)
  t465 = extract<55:48>(v6139)
  t466 = extract<47:40>(v6139)
  t467 = extract<39:32>(v6139)
  t468 = extract<31:24>(v6139)
  t469 = extract<23:16>(v6139)
  t470 = extract<15:8>(v6139)
  t471 = extract<31:0>(v6196)
  t472 = extract<63:56>(v6347)
  t473 = extract<55:48>(v6347)
  t474 = extract<47:40>(v6347)
  t475 = extract<39:32>(v6347)
  t476 = extract<31:24>(v6347)
  t477 = extract<23:16>(v6347)
  t478 = extract<15:8>(v6347)
  t479 = extract<31:0>(v6370)
  t480 = (v6380 & 0x1ffffff)
  t481 = extract<31:0>(v6439)
  t482 = -(v6404)
  t483 = (v6446 + extract<31:0>(v6472))
  t484 = (v6491 & 0x1ffffff)
  t485 = (v6491 - v6449)
  t486 = (v6510 - extract<31:0>(v6489))
  t487 = (0x1ffffff & v6519)
  t488 = extract<31:0>(v6557)
  t489 = -(v6502)
  t490 = (extract<31:0>(v6439) + extract<31:0>(v6472))
  t491 = (v6591 & 0x1ffffff)
  t492 = (extract<31:0>(v6614) & extract<31:0>(v6472))
  t493 = (v6616 | extract<31:0>(v6589))
  t494 = (v6528 - v6502)
  t495 = extract<63:56>(v6649)
  t496 = extract<55:48>(v6649)
  t497 = extract<47:40>(v6649)
  t498 = extract<39:32>(v6649)
  t499 = extract<31:24>(v6649)
  t500 = extract<23:16>(v6649)
  t501 = extract<15:8>(v6649)
  t502 = extract<63:56>(v6026)
  t503 = extract<55:48>(v6026)
  t504 = extract<47:40>(v6026)
  t505 = extract<39:32>(v6026)
  t506 = extract<31:24>(v6026)
  t507 = extract<23:16>(v6026)
  t508 = extract<15:8>(v6026)
  t509 = extract<63:56>(v6673)
  t510 = extract<55:48>(v6673)
  t511 = extract<47:40>(v6673)
  t512 = extract<39:32>(v6673)
  t513 = extract<31:24>(v6673)
  t514 = extract<23:16>(v6673)
  t515 = extract<15:8>(v6673)
  t516 = extract<63:56>(v6686)
  t517 = extract<55:48>(v6686)
  t518 = extract<47:40>(v6686)
  t519 = extract<39:32>(v6686)
  t520 = extract<31:24>(v6686)
  t521 = extract<23:16>(v6686)
  t522 = extract<15:8>(v6686)
  t523 = (v6449 + extract<31:0>(v6489))
  t524 = -(v6703)
  t525 = (v6712 & 0x1ffffff)
  t526 = (extract<31:0>(v6735) & extract<31:0>(v6489))
  t527 = (v6737 | extract<31:0>(v6701))
  t528 = (v6745 + v6566)
  t529 = (v6762 + v6624)
  t530 = (v6771 - v6753)
  t531 = extract<63:56>(v6901)
  t532 = extract<55:48>(v6901)
  t533 = extract<47:40>(v6901)
  t534 = extract<39:32>(v6901)
  t535 = extract<31:24>(v6901)
  t536 = extract<23:16>(v6901)
  t537 = extract<15:8>(v6901)
  t538 = extract<63:56>(v6998)
  t539 = extract<55:48>(v6998)
  t540 = extract<47:40>(v6998)
  t541 = extract<39:32>(v6998)
  t542 = extract<31:24>(v6998)
  t543 = extract<23:16>(v6998)
  t544 = extract<15:8>(v6998)
  t545 = extract<63:56>(v7031)
  t546 = extract<55:48>(v7031)
  t547 = extract<47:40>(v7031)
  t548 = extract<39:32>(v7031)
  t549 = extract<31:24>(v7031)
  t550 = extract<23:16>(v7031)
  t551 = extract<15:8>(v7031)
  t552 = extract<63:56>(v7066)
  t553 = extract<55:48>(v7066)
  t554 = extract<47:40>(v7066)
  t555 = extract<39:32>(v7066)
  t556 = extract<31:24>(v7066)
  t557 = extract<23:16>(v7066)
  t558 = extract<15:8>(v7066)
  t559 = extract<63:56>(v7208)
  t560 = extract<55:48>(v7208)
  t561 = extract<47:40>(v7208)
  t562 = extract<39:32>(v7208)
  t563 = extract<31:24>(v7208)
  t564 = extract<23:16>(v7208)
  t565 = extract<15:8>(v7208)
  t566 = extract<63:56>(v7245)
  t567 = extract<55:48>(v7245)
  t568 = extract<47:40>(v7245)
  t569 = extract<39:32>(v7245)
  t570 = extract<31:24>(v7245)
  t571 = extract<23:16>(v7245)
  t572 = extract<15:8>(v7245)
  t573 = extract<63:56>(v7282)
  t574 = extract<55:48>(v7282)
  t575 = extract<47:40>(v7282)
  t576 = extract<39:32>(v7282)
  t577 = extract<31:24>(v7282)
  t578 = extract<23:16>(v7282)
  t579 = extract<15:8>(v7282)
  t580 = extract<63:56>(v7397)
  t581 = extract<55:48>(v7397)
  t582 = extract<47:40>(v7397)
  t583 = extract<39:32>(v7397)
  t584 = extract<31:24>(v7397)
  t585 = extract<23:16>(v7397)
  t586 = extract<15:8>(v7397)
  t587 = extract<63:56>(v7484)
  t588 = extract<55:48>(v7484)
  t589 = extract<47:40>(v7484)
  t590 = extract<39:32>(v7484)
  t591 = extract<31:24>(v7484)
  t592 = extract<23:16>(v7484)
  t593 = extract<15:8>(v7484)
  t594 = extract<63:56>(v7647)
  t595 = extract<55:48>(v7647)
  t596 = extract<47:40>(v7647)
  t597 = extract<39:32>(v7647)
  t598 = extract<31:24>(v7647)
  t599 = extract<23:16>(v7647)
  t600 = extract<15:8>(v7647)
  t601 = extract<63:56>(v7677)
  t602 = extract<55:48>(v7677)
  t603 = extract<47:40>(v7677)
  t604 = extract<39:32>(v7677)
  t605 = extract<31:24>(v7677)
  t606 = extract<23:16>(v7677)
  t607 = extract<15:8>(v7677)
  t608 = extract<7:0>(v7818)
  t609 = (0x2 * extract<7:0>(v7818))
  t610 = (0x3 * extract<7:0>(v7818))
  t611 = (0x4 * extract<7:0>(v7818))
  t612 = (0x5 * extract<7:0>(v7818))
  t613 = (0x6 * extract<7:0>(v7818))
  t614 = (0x7 * extract<7:0>(v7818))
  t615 = (0x8 * extract<7:0>(v7818))
  t616 = (0x9 * extract<7:0>(v7818))
  t617 = (0xa * extract<7:0>(v7818))
  t618 = (0xb * extract<7:0>(v7818))
  t619 = (0xc * extract<7:0>(v7818))
  t620 = (0xd * extract<7:0>(v7818))
  t621 = (0xe * extract<7:0>(v7818))
  t622 = (0xf * extract<7:0>(v7818))
  t623 = (0x10 * extract<7:0>(v7818))
  t624 = (0x11 * extract<7:0>(v7818))
  t625 = (0x12 * extract<7:0>(v7818))
  t626 = (0x13 * extract<7:0>(v7818))
  t627 = (0x14 * extract<7:0>(v7818))
  t628 = (0x15 * extract<7:0>(v7818))
  t629 = (0x16 * extract<7:0>(v7818))
  t630 = (0x17 * extract<7:0>(v7818))
  t631 = (0x18 * extract<7:0>(v7818))
  t632 = (0x19 * extract<7:0>(v7818))
  t633 = (0x1a * extract<7:0>(v7818))
  t634 = (0x1b * extract<7:0>(v7818))
  t635 = (0x1c * extract<7:0>(v7818))
  t636 = (0x1d * extract<7:0>(v7818))
  t637 = (0x1e * extract<7:0>(v7818))
  t638 = (0x1f * extract<7:0>(v7818))
  t639 = (0x20 * extract<7:0>(v7818))
  t640 = (0x21 * extract<7:0>(v7818))
  t641 = (0x22 * extract<7:0>(v7818))
  t642 = (0x23 * extract<7:0>(v7818))
  t643 = (0x24 * extract<7:0>(v7818))
  t644 = (0x25 * extract<7:0>(v7818))
  t645 = (0x26 * extract<7:0>(v7818))
  t646 = (0x27 * extract<7:0>(v7818))
  t647 = (0x28 * extract<7:0>(v7818))
  t648 = (0x29 * extract<7:0>(v7818))
  t649 = (0x2a * extract<7:0>(v7818))
  t650 = (0x2b * extract<7:0>(v7818))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a1721b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141433ba7: mov rbp, rsp
    rbp = v2770;

    // 0x141433bb1: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141433bb9: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141433bd5: mov rcx, rdx
    rcx = v2805;

    // 0x141433bdb: mov rsi, rcx
    rsi = v2809;

    // 0x141433c15: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141433c35: mov rsi, r9
    rsi = v2894;

    // 0x141433c38: or rsi, r10
    rsi = v2854;

    // 0x141433c3b: imul r8, rsi
    r8 = v2829;

    // 0x141433c59: mov r8, rdx
    r8 = v2956;

    // 0x141433c6c: imul r9, rsi
    r9 = v2976;

    // 0x141433c97: imul r8, rsi
    r8 = v3034;

    // 0x141433cd6: imul r8, rdi
    r8 = v3112;

    // 0x141433ced: mov r9, r8
    r9 = v3124;

    // 0x141433cfd: imul rsi, r10
    rsi = v3153;

    // 0x141433d4e: add r9, rdx
    r9 = v3259;

    // 0x141433d55: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141433d5d: mov rsi, r8
    rsi = v3290;

    // 0x141433d6e: mov rax, rsi
    rax = v3294;

    // 0x141433d74: mov rcx, rax
    rcx = v3305;

    // 0x141433da5: add rax, rcx
    rax = v3310;

    // 0x141433db4: mov r8, rax
    r8 = v3376;

    // 0x141433dba: add r8, r8
    r8 = v3396;

    // 0x141433dbd: lea rcx, [rax + rsi]
    rcx = v3392;

    // 0x141433dc1: mov r9, rcx
    r9 = v3411;

    // 0x141433dc4: sub rcx, r8
    rcx = v3411;

    // 0x141433dca: mov r8, rax
    r8 = v3376;

    // 0x141433e29: mov rax, r11
    rax = v2875;

    // 0x141433e49: imul rcx, rdi
    rcx = v3586;

    // 0x141433e5d: imul rsi, r10
    rsi = v3625;

    // 0x141433e6e: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141433e80: mov rsi, rcx
    rsi = v3664;

    // 0x141433e83: mov rbx, rcx
    rbx = v3664;

    // 0x141433e86: xor rsi, rax
    rsi = t1;

    // 0x141433e89: imul rsi, rax
    rsi = t2;

    // 0x141433e8d: mov rcx, rsi
    rcx = v3679;

    // 0x141433e90: shr rcx, 0x3c
    rcx = t3;

    // 0x141433e94: mov rdx, rsi
    rdx = v3679;

    // 0x141433e97: shr rdx, 0x20
    rdx = t4;

    // 0x141433e9b: shr rdx, cl
    rdx = t5;

    // 0x141433ea8: mov r9, rbx
    r9 = v3670;

    // 0x141433eab: xor r9, r8
    r9 = t6;

    // 0x141433eae: imul r9, r8
    r9 = t7;

    // 0x141433eb2: mov rcx, r9
    rcx = v3719;

    // 0x141433eb5: shr rcx, 0x3c
    rcx = t8;

    // 0x141433eb9: mov r11, r9
    r11 = v3719;

    // 0x141433ebc: shr r11, 0x20
    r11 = t9;

    // 0x141433ec0: shr r11, cl
    r11 = t10;

    // 0x141433ec3: xor rdx, rsi
    rdx = t11;

    // 0x141433ec6: imul rdx, rax
    rdx = t12;

    // 0x141433eca: xor r11, r9
    r11 = t13;

    // 0x141433ecd: imul r11, r8
    r11 = t14;

    // 0x141433edb: mov r8, rbx
    r8 = v3670;

    // 0x141433ede: xor r8, rsi
    r8 = t15;

    // 0x141433ee1: imul r8, rsi
    r8 = t16;

    // 0x141433ee5: mov rcx, r8
    rcx = v3781;

    // 0x141433ee8: shr rcx, 0x3c
    rcx = t17;

    // 0x141433eec: mov rax, r8
    rax = v3781;

    // 0x141433eef: shr rax, 0x20
    rax = t18;

    // 0x141433ef3: shr rax, cl
    rax = t19;

    // 0x141433ef6: xor rax, r8
    rax = t20;

    // 0x141433ef9: imul rax, rsi
    rax = t21;

    // 0x141433efd: xor rax, rdx
    rax = t22;

    // 0x141433f0a: mov r8, rbx
    r8 = v3670;

    // 0x141433f14: xor r8, rsi
    r8 = t23;

    // 0x141433f17: imul r8, rsi
    r8 = t24;

    // 0x141433f1b: mov rcx, r8
    rcx = v3850;

    // 0x141433f1e: shr rcx, 0x3c
    rcx = t25;

    // 0x141433f22: mov r9, r8
    r9 = v3850;

    // 0x141433f25: shr r9, 0x20
    r9 = t26;

    // 0x141433f29: shr r9, cl
    r9 = t27;

    // 0x141433f36: xor rcx, rax
    rcx = t28;

    // 0x141433f39: xor r9, r8
    r9 = t29;

    // 0x141433f3c: imul r9, rsi
    r9 = t30;

    // 0x141433f40: xor r9, rdx
    r9 = t31;

    // 0x141433f4d: xor r8, r9
    r8 = t32;

    // 0x141433f50: xor r11, rdx
    r11 = t33;

    // 0x141433f61: add rax, r11
    rax = t34;

    // 0x141433f66: or r8, rcx
    r8 = t35;

    // 0x141433f69: sete sil
    rsi = t36;

    // 0x141433f77: mov r9, rbx
    r9 = v3670;

    // 0x141433f7a: xor r9, r8
    r9 = t37;

    // 0x141433f7d: imul r9, r8
    r9 = t38;

    // 0x141433f81: mov rcx, r9
    rcx = v3970;

    // 0x141433f84: shr rcx, 0x3c
    rcx = t39;

    // 0x141433f88: mov r11, r9
    r11 = v3970;

    // 0x141433f8b: shr r11, 0x20
    r11 = t40;

    // 0x141433f8f: shr r11, cl
    r11 = t41;

    // 0x141433f92: xor r11, r9
    r11 = t42;

    // 0x141433f95: imul r11, r8
    r11 = t43;

    // 0x141433f99: xor r11, rdx
    r11 = t44;

    // 0x141433fab: sete dl
    rdx = t45;

    // 0x141433fae: mov r11, rdx
    r11 = v4034;

    // 0x141433fb1: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141433fb6: mov r13, r12
    r13 = v2673;

    // 0x141433fc7: mov r9, rcx
    r9 = v4038;

    // 0x141433fca: mov rbx, rcx
    rbx = v4038;

    // 0x141433fcd: xor r9, r8
    r9 = t46;

    // 0x141433fd0: imul r9, r8
    r9 = t47;

    // 0x141433fd4: mov rcx, r9
    rcx = v4066;

    // 0x141433fd7: shr rcx, 0x3c
    rcx = t48;

    // 0x141433fdb: mov rdx, r9
    rdx = v4066;

    // 0x141433fde: shr rdx, 0x20
    rdx = t49;

    // 0x141433fe2: shr rdx, cl
    rdx = t50;

    // 0x141433fe5: and r11d, esi
    r11 = t51;

    // 0x141433fe8: mov r14, r11
    r14 = v4096;

    // 0x141433ff2: xor rdx, r9
    rdx = t52;

    // 0x141433ff5: imul rdx, r8
    rdx = t53;

    // 0x141434003: mov r8, rbx
    r8 = v4057;

    // 0x141434006: xor r8, rsi
    r8 = t54;

    // 0x141434009: imul r8, rsi
    r8 = t55;

    // 0x14143400d: mov rcx, r8
    rcx = v4138;

    // 0x141434010: shr rcx, 0x3c
    rcx = t56;

    // 0x141434014: mov r9, r8
    r9 = v4138;

    // 0x141434017: shr r9, 0x20
    r9 = t57;

    // 0x14143401b: shr r9, cl
    r9 = t58;

    // 0x14143401e: xor r9, r8
    r9 = t59;

    // 0x141434021: imul r9, rsi
    r9 = t60;

    // 0x141434025: xor r9, rdx
    r9 = t61;

    // 0x141434032: xor rsi, r9
    rsi = t62;

    // 0x14143403f: mov r11, rbx
    r11 = v4057;

    // 0x141434042: xor r11, r9
    r11 = t63;

    // 0x141434045: imul r11, r9
    r11 = t64;

    // 0x141434049: mov rcx, r11
    rcx = v4205;

    // 0x14143404c: shr rcx, 0x3c
    rcx = t65;

    // 0x141434050: mov r8, r11
    r8 = v4205;

    // 0x141434053: shr r8, 0x20
    r8 = t66;

    // 0x141434057: shr r8, cl
    r8 = t67;

    // 0x14143405a: xor r8, r11
    r8 = t68;

    // 0x14143405d: imul r8, r9
    r8 = t69;

    // 0x141434061: xor r8, rdx
    r8 = t70;

    // 0x14143406e: mov r11, rbx
    r11 = v4057;

    // 0x141434071: mov r12, rbx
    r12 = v4057;

    // 0x14143407b: xor r11, r9
    r11 = t71;

    // 0x14143407e: imul r11, r9
    r11 = t72;

    // 0x141434082: mov rcx, r11
    rcx = v4276;

    // 0x141434085: shr rcx, 0x3c
    rcx = t73;

    // 0x141434089: mov rbx, r11
    rbx = v4276;

    // 0x14143408c: shr rbx, 0x20
    rbx = t74;

    // 0x141434090: shr rbx, cl
    rbx = t75;

    // 0x14143409d: xor rcx, r8
    rcx = t76;

    // 0x1414340a0: or rcx, rsi
    rcx = t77;

    // 0x1414340a3: xor rbx, r11
    rbx = t78;

    // 0x1414340a6: imul rbx, r9
    rbx = t79;

    // 0x1414340aa: xor rbx, rdx
    rbx = t80;

    // 0x1414340b7: xor r8, rbx
    r8 = t81;

    // 0x1414340ba: imul rax, r14
    rax = t82;

    // 0x1414340d2: sub rsi, rax
    rsi = t83;

    // 0x1414340d5: imul rsi, r9
    rsi = v4374;

    // 0x1414340dc: or r8, rcx
    r8 = t84;

    // 0x1414340df: sete r9b
    r9 = t85;

    // 0x1414340e3: mov r11, r9
    r11 = v4400;

    // 0x1414340f0: mov r9, r12
    r9 = v4256;

    // 0x1414340f3: xor r9, r8
    r9 = t86;

    // 0x1414340f6: imul r9, r8
    r9 = t87;

    // 0x1414340fa: mov rcx, r9
    rcx = v4415;

    // 0x1414340fd: shr rcx, 0x3c
    rcx = t88;

    // 0x141434101: mov rbx, r9
    rbx = v4415;

    // 0x141434104: shr rbx, 0x20
    rbx = t89;

    // 0x141434108: shr rbx, cl
    rbx = t90;

    // 0x14143410b: and r11d, edi
    r11 = t91;

    // 0x141434112: xor rbx, r9
    rbx = t92;

    // 0x141434115: imul rbx, r8
    rbx = t93;

    // 0x141434119: xor rbx, rdx
    rbx = t94;

    // 0x141434123: add rsi, rax
    rsi = t95;

    // 0x141434126: mov rax, rbx
    rax = v4474;

    // 0x141434129: sub rax, rsi
    rax = t96;

    // 0x141434136: add r12, rax
    r12 = t97;

    // 0x141434139: imul r12, r11
    r12 = t98;

    // 0x14143413d: add r12, rsi
    r12 = t99;

    // 0x14143414e: mov rdi, rax
    rdi = v4532;

    // 0x141434151: mov r9, rax
    r9 = v4532;

    // 0x14143415b: mov rcx, rdi
    rcx = v4547;

    // 0x141434162: mov rsi, rdi
    rsi = v4547;

    // 0x141434169: shr rsi, cl
    rsi = v4562;

    // 0x141434176: mov r11, rax
    r11 = v4532;

    // 0x141434180: mov rcx, r11
    rcx = v4587;

    // 0x141434187: mov rax, r11
    rax = v4587;

    // 0x1414341b9: mov rdi, r9
    rdi = v4538;

    // 0x1414341c3: mov rcx, rdi
    rcx = v4665;

    // 0x1414341ca: mov r8, rdi
    r8 = v4665;

    // 0x1414341f5: mov r8, r9
    r8 = v4538;

    // 0x141434206: mov rcx, r8
    rcx = v4743;

    // 0x14143420d: mov r11, r8
    r11 = v4743;

    // 0x141434248: sub r14, r12
    r14 = t100;

    // 0x141434252: imul r14, rdx
    r14 = v4828;

    // 0x141434264: mov r8, rcx
    r8 = v4864;

    // 0x141434275: mov rsi, r9
    rsi = v4538;

    // 0x14143427f: mov rcx, rsi
    rcx = v4895;

    // 0x141434286: mov rdi, rsi
    rdi = v4895;

    // 0x1414342a1: mov rax, rdi
    rax = v4935;

    // 0x1414342a4: sub rax, r12
    rax = t101;

    // 0x1414342a7: sub rax, r14
    rax = t102;

    // 0x1414342b4: add r13, rax
    r13 = t103;

    // 0x1414342b7: mov rax, qword ptr [rbp - 0x58]
    rax = v3290;

    // 0x1414342bb: mov rdi, rax
    rdi = v4981;

    // 0x1414342c8: xor rdi, r9
    rdi = v4985;

    // 0x1414342cf: mov rcx, rdi
    rcx = v4994;

    // 0x1414342d6: mov rdx, rdi
    rdx = v4994;

    // 0x1414342e0: mov r10, rax
    r10 = v4981;

    // 0x1414342ed: xor r10, r11
    r10 = v5025;

    // 0x1414342f4: mov rcx, r10
    rcx = v5034;

    // 0x1414342fb: mov rsi, r10
    rsi = v5034;

    // 0x141434323: mov r11, rax
    r11 = v4981;

    // 0x141434326: mov rdx, rax
    rdx = v4981;

    // 0x141434333: xor rdx, rax
    rdx = v5105;

    // 0x14143433a: mov rcx, rdx
    rcx = v5114;

    // 0x141434341: mov r10, rdx
    r10 = v5114;

    // 0x141434369: mov r8, qword ptr [rbp - 8]
    r8 = v3212;

    // 0x141434370: lea rdx, [r14 + r13]
    rdx = v4849;

    // 0x141434374: add rdx, r12
    rdx = t104;

    // 0x141434381: sub r9, rdx
    r9 = t105;

    // 0x141434398: mov rdi, r11
    rdi = v5101;

    // 0x14143439b: mov r8, r11
    r8 = v5101;

    // 0x1414343a8: xor rdi, r10
    rdi = v5242;

    // 0x1414343af: mov rcx, rdi
    rcx = v5251;

    // 0x1414343b6: mov r11, rdi
    r11 = v5251;

    // 0x1414343da: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x1414343de: mov r11, qword ptr [rcx]
    r11 = v2710;

    // 0x1414343e8: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x1414343f3: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x1414343fb: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x141434409: mov rax, qword ptr [rcx + 0xf8]
    rax = v2053;

    // 0x141434414: mov rax, qword ptr [rcx + 0x100]
    rax = v2055;

    // 0x141434422: mov rax, qword ptr [rcx + 0x120]
    rax = v2057;

    // 0x141434430: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x14143443e: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x14143444c: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x141434464: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2928;

    // 0x14143447d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2996;

    // 0x141434496: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3065;

    // 0x1414344a9: mov rdi, r8
    rdi = v5240;

    // 0x1414344b6: xor rdi, r8
    rdi = v5502;

    // 0x1414344bd: mov rcx, rdi
    rcx = v5511;

    // 0x1414344c4: mov rax, rdi
    rax = v5511;

    // 0x1414344e5: sub rax, r12
    rax = t106;

    // 0x1414344e8: sub rax, r14
    rax = t107;

    // 0x1414344eb: sub rax, r13
    rax = v5586;

    // 0x1414344ee: sub rax, r9
    rax = v5594;

    // 0x1414344fb: add rdi, rax
    rdi = t108;

    // 0x1414344fe: add rdx, r11
    rdx = t109;

    // 0x141434501: add rdx, r9
    rdx = v5620;

    // 0x14143450e: add rax, rdx
    rax = t110;

    // 0x141434511: mov rdx, rax
    rdx = v5638;

    // 0x141434518: mov r13, qword ptr [rbp - 0x90]
    r13 = v2794;

    // 0x141434528: mov rax, r10
    rax = v5468;

    // 0x14143452e: add rdx, rdi
    rdx = v5646;

    // 0x141434535: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4057;

    // 0x14143453c: sub rax, rcx
    rax = t111;

    // 0x14143453f: imul rax, qword ptr [rbp - 0x60]
    rax = v5701;

    // 0x141434544: add rax, rcx
    rax = t112;

    // 0x141434551: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3670;

    // 0x141434558: and rcx, rbx
    rcx = t113;

    // 0x14143455b: add rcx, rcx
    rcx = t114;

    // 0x141434568: add rdx, rbx
    rdx = t115;

    // 0x14143456b: mov rdi, rdx
    rdi = v5742;

    // 0x14143456e: sub rdx, rcx
    rdx = t116;

    // 0x141434571: mov r14, qword ptr [rbp - 0x88]
    r14 = v5330;

    // 0x141434578: mov rsi, r14
    rsi = v5760;

    // 0x14143457b: sub rsi, rax
    rsi = t117;

    // 0x14143457e: mov r10, qword ptr [rbp - 0x50]
    r10 = v4445;

    // 0x141434582: mov rcx, r10
    rcx = v5772;

    // 0x141434585: imul rcx, rsi
    rcx = t118;

    // 0x141434589: mov r8, qword ptr [rbp - 0x80]
    r8 = v4864;

    // 0x14143458d: or r8, qword ptr [rbp - 0x30]
    r8 = v4836;

    // 0x141434591: mov r12, r8
    r12 = v5782;

    // 0x141434594: mov r8, rbx
    r8 = v5723;

    // 0x1414345a1: and r8, r11
    r8 = t119;

    // 0x1414345a4: and rdi, r11
    rdi = t120;

    // 0x1414345a7: mov r9, rbx
    r9 = v5723;

    // 0x1414345aa: shr r9, 0x26
    r9 = t121;

    // 0x1414345ae: shr rbx, 0x25
    rbx = t122;

    // 0x1414345b2: and ebx, 0x37354fd
    rbx = t123;

    // 0x1414345bb: adc r9d, 0
    r9 = t124;

    // 0x1414345bf: and rdx, r11
    rdx = t125;

    // 0x1414345c5: sbb r9d, ebx
    r9 = t126;

    // 0x1414345d2: mov r8, qword ptr [rbp - 0x38]
    r8 = v3271;

    // 0x1414345d6: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3645;

    // 0x1414345e1: add r9d, 0x3b9aa7e
    r9 = t127;

    // 0x1414345e8: shl r9, 0x26
    r9 = t128;

    // 0x1414345ec: sub rdx, rax
    rdx = t129;

    // 0x1414345ef: add rdx, r9
    rdx = t130;

    // 0x1414345fc: imul rdi, r14
    rdi = t131;

    // 0x141434600: sub rdx, rcx
    rdx = t132;

    // 0x141434607: imul rdx, r12
    rdx = v5929;

    // 0x14143460b: sub rdi, rax
    rdi = t133;

    // 0x14143460e: sub rdi, rcx
    rdi = t134;

    // 0x141434611: sub rdi, rdx
    rdi = t135;

    // 0x141434614: add rdx, rcx
    rdx = t136;

    // 0x141434617: sub rsi, rdx
    rsi = t137;

    // 0x14143461a: add rdx, rax
    rdx = t138;

    // 0x14143461d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5205;

    // 0x141434625: sub rsi, rdi
    rsi = v5984;

    // 0x141434628: add rdx, rdi
    rdx = v5992;

    // 0x14143462f: add rdx, rsi
    rdx = v6014;

    // 0x141434632: mov rdi, qword ptr [rbp - 8]
    rdi = v5343;

    // 0x141434636: mov r8, qword ptr [rbp - 0x98]
    r8 = v5408;

    // 0x14143463d: sub rdi, r8
    rdi = t139;

    // 0x141434640: mov rax, r13
    rax = v5652;

    // 0x14143464b: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2894;

    // 0x14143464f: or rbx, rax
    rbx = v6052;

    // 0x141434652: or rbx, r12
    rbx = v5789;

    // 0x141434655: mov rsi, rcx
    rsi = v6000;

    // 0x141434658: or rsi, r15
    rsi = v5542;

    // 0x14143465f: mov r12, r15
    r12 = v5542;

    // 0x141434666: or rsi, r10
    rsi = v5772;

    // 0x141434669: or rsi, rbx
    rsi = t140;

    // 0x141434670: mov rcx, rdi
    rcx = v6038;

    // 0x141434673: imul rcx, rsi
    rcx = t141;

    // 0x141434677: add rcx, r8
    rcx = t142;

    // 0x14143467e: mov r9, qword ptr [rbp - 0x58]
    r9 = v3290;

    // 0x141434682: mov rdi, r9
    rdi = v6158;

    // 0x14143468f: or rdi, r8
    rdi = v6162;

    // 0x141434692: lea rcx, [r9 + r8]
    rcx = v6162;

    // 0x141434696: mov rsi, rcx
    rsi = v6171;

    // 0x14143469c: mov rdi, r9
    rdi = v6158;

    // 0x1414346a3: mov r15, qword ptr [rbp - 0x78]
    r15 = v5369;

    // 0x1414346a7: mov r9, r15
    r9 = v6192;

    // 0x1414346aa: shr r9, 0x26
    r9 = t143;

    // 0x1414346ae: add r9d, edi
    r9 = t144;

    // 0x1414346b1: mov rdi, r15
    rdi = v6192;

    // 0x1414346b4: and rdi, r11
    rdi = t145;

    // 0x1414346c4: lea r8, [rcx + r15]
    r8 = v6192;

    // 0x1414346c8: and r8, r11
    r8 = t146;

    // 0x1414346ce: adc r14d, r9d
    r14 = t144;

    // 0x1414346d7: sbb r14d, 0
    r14 = t144;

    // 0x1414346db: shl r14, 0x26
    r14 = t147;

    // 0x1414346df: or r14, r8
    r14 = t148;

    // 0x1414346ec: imul rcx, r14
    rcx = t149;

    // 0x1414346fa: imul rsi, r14
    rsi = t150;

    // 0x1414346fe: add rsi, qword ptr [rbp - 0xc0]
    rsi = t151;

    // 0x141434705: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3182;

    // 0x141434709: or rdi, rax
    rdi = v6327;

    // 0x14143470c: or rdi, r12
    rdi = v6329;

    // 0x14143470f: imul rdi, rsi
    rdi = v6319;

    // 0x141434713: add rdi, rcx
    rdi = t152;

    // 0x14143471a: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5468;

    // 0x141434724: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5421;

    // 0x14143472b: or eax, r10d
    rax = t153;

    // 0x14143472e: lea edi, [r11 + r10]
    rdi = t154;

    // 0x141434732: mov r14d, edi
    r14 = t154;

    // 0x141434743: and r14d, r9d
    r14 = t155;

    // 0x141434749: mov rsi, r11
    rsi = v6366;

    // 0x141434756: mov rcx, r10
    rcx = v6370;

    // 0x141434759: shr rcx, 0x19
    rcx = t156;

    // 0x14143475d: lea r13d, [rsi + rcx]
    r13 = t157;

    // 0x141434761: or esi, ecx
    rsi = t158;

    // 0x141434769: seta r8b
    r8 = t159;

    // 0x141434773: seta r15b
    r15 = t160;

    // 0x141434777: add r13d, r8d
    r13 = t161;

    // 0x14143477a: mov eax, r13d
    rax = t161;

    // 0x14143477d: and eax, r9d
    rax = t162;

    // 0x141434780: sub r13d, esi
    r13 = t163;

    // 0x141434783: sub r13d, r15d
    r13 = t164;

    // 0x141434786: and r9d, r13d
    r9 = t165;

    // 0x141434789: shl r13, 0x19
    r13 = t166;

    // 0x14143478d: or rdi, r13
    rdi = v6536;

    // 0x141434794: shr r10, 0x32
    r10 = t167;

    // 0x14143479b: or r13d, r10d
    r13 = t168;

    // 0x1414347a4: seta r14b
    r14 = t169;

    // 0x1414347a8: add ecx, r8d
    rcx = t170;

    // 0x1414347b4: sete r12b
    r12 = t171;

    // 0x1414347b8: and r12d, r8d
    r12 = t172;

    // 0x1414347bb: or r12d, r14d
    r12 = t173;

    // 0x1414347c3: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x1414347c7: mov r8, qword ptr [rbp - 0x28]
    r8 = v5680;

    // 0x1414347d2: mov rdx, qword ptr [rbp - 8]
    rdx = v6139;

    // 0x1414347da: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6347;

    // 0x1414347e2: mov r8, rax
    r8 = v6647;

    // 0x1414347e5: seta cl
    rcx = t174;

    // 0x1414347e8: add esi, r15d
    rsi = t175;

    // 0x1414347eb: neg esi
    rsi = t176;

    // 0x1414347f5: sete al
    rax = t177;

    // 0x1414347f8: and eax, r15d
    rax = t178;

    // 0x1414347fb: or eax, ecx
    rax = t179;

    // 0x1414347fd: add eax, r13d
    rax = t180;

    // 0x141434800: add r11d, r10d
    r11 = t181;

    // 0x141434803: add r11d, r12d
    r11 = t182;

    // 0x141434806: sub r11d, eax
    r11 = t183;

    // 0x141434813: and rax, rdi
    rax = t184;

    // 0x141434816: shl r11, 0x32
    r11 = t185;

    // 0x14143481a: or rax, r11
    rax = t186;

    // 0x14143481d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4445;

    // 0x141434821: or rbx, rsi
    rbx = t187;

    // 0x14143482e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5356;

    // 0x141434835: imul rcx, rdx
    rcx = t188;

    // 0x141434839: sub rdx, rax
    rdx = t189;

    // 0x14143483c: imul rbx, rdx
    rbx = t190;

    // 0x141434840: sub rcx, rax
    rcx = t191;

    // 0x141434843: add rax, rbx
    rax = t192;

    // 0x141434846: sub rcx, rbx
    rcx = t193;

    // 0x141434849: sub rdx, rbx
    rdx = t194;

    // 0x14143484c: mov r14, qword ptr [rbp - 0x68]
    r14 = v5205;

    // 0x141434854: add rax, rcx
    rax = v6849;

    // 0x141434857: sub rdx, rcx
    rdx = v6865;

    // 0x14143485a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5542;

    // 0x141434862: add rdx, rax
    rdx = v6879;

    // 0x14143486c: mov r15, r8
    r15 = v6699;

    // 0x14143486f: mov rax, qword ptr [rbp - 0x40]
    rax = v3915;

    // 0x141434873: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4474;

    // 0x14143487a: sub rcx, rax
    rcx = t195;

    // 0x141434887: add r11, rcx
    r11 = t196;

    // 0x14143488a: mov rcx, rsi
    rcx = v6812;

    // 0x14143488d: imul r11, rsi
    r11 = t197;

    // 0x141434891: add r11, rax
    r11 = t198;

    // 0x141434894: mov rax, qword ptr [rbp - 0x108]
    rax = v4935;

    // 0x14143489b: sub rax, r11
    rax = t199;

    // 0x1414348a8: add rsi, rax
    rsi = t200;

    // 0x1414348b5: mov r9, qword ptr [rbp - 0x120]
    r9 = v4096;

    // 0x1414348bc: imul r10, r9
    r10 = t201;

    // 0x1414348ca: add r8, r10
    r8 = t202;

    // 0x1414348cd: mov rax, qword ptr [rbp - 0x60]
    rax = v4354;

    // 0x1414348d1: imul r8, rax
    r8 = v6988;

    // 0x1414348d9: sub r10, r8
    r10 = t203;

    // 0x1414348e6: add r8, r10
    r8 = t204;

    // 0x1414348e9: imul r8, rcx
    r8 = t205;

    // 0x1414348f1: mov rbx, rcx
    rbx = v6944;

    // 0x1414348f4: sub r10, r8
    r10 = t206;

    // 0x141434901: add r8, r10
    r8 = t207;

    // 0x141434904: imul r8, qword ptr [rbp - 0x30]
    r8 = v7058;

    // 0x14143490d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4864;

    // 0x141434923: imul r9, r12
    r9 = t208;

    // 0x141434927: sub r10, r8
    r10 = t209;

    // 0x14143492a: add r12, r10
    r12 = t210;

    // 0x141434931: lea r8, [r11 + rsi]
    r8 = v6950;

    // 0x14143493f: sub rsi, r8
    rsi = t211;

    // 0x141434946: sub r10, r12
    r10 = v7104;

    // 0x141434953: add r13, r10
    r13 = t212;

    // 0x14143495a: or r14, rax
    r14 = v6996;

    // 0x14143495d: or r14, rdi
    r14 = v7162;

    // 0x141434964: or r14, rbx
    r14 = t213;

    // 0x141434967: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3290;

    // 0x14143496b: mov rbx, rdi
    rbx = v7190;

    // 0x14143496e: mov rax, qword ptr [rbp - 0x128]
    rax = v3539;

    // 0x141434978: imul rbx, r14
    rbx = t214;

    // 0x14143497c: add rbx, rax
    rbx = t215;

    // 0x141434986: mov rax, qword ptr [rbp - 0xe8]
    rax = v5382;

    // 0x14143498d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5451;

    // 0x141434994: sub rax, rcx
    rax = v7227;

    // 0x141434997: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6115;

    // 0x14143499b: imul rax, rdx
    rax = t216;

    // 0x14143499f: add rax, rcx
    rax = v7241;

    // 0x1414349ab: mov rax, qword ptr [rbp - 0xf8]
    rax = v5395;

    // 0x1414349b2: mov r14, rax
    r14 = v7266;

    // 0x1414349b5: sub r14, rbx
    r14 = v7268;

    // 0x1414349b8: imul r14, rdx
    r14 = t217;

    // 0x1414349bc: add r14, rbx
    r14 = v7278;

    // 0x1414349c6: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5485;

    // 0x1414349cd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5369;

    // 0x1414349d1: sub rbx, rcx
    rbx = t218;

    // 0x1414349d4: imul rbx, qword ptr [rbp - 0x60]
    rbx = v7305;

    // 0x1414349d9: add rbx, rcx
    rbx = t219;

    // 0x1414349dc: mov r14, qword ptr [rbp - 0x100]
    r14 = v5434;

    // 0x1414349e3: sub r14, rbx
    r14 = t220;

    // 0x1414349e6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4445;

    // 0x1414349ea: imul rcx, r14
    rcx = t221;

    // 0x1414349ee: sub rax, rbx
    rax = t222;

    // 0x1414349f1: sub rax, rcx
    rax = t223;

    // 0x1414349f4: imul rax, qword ptr [rbp - 0x20]
    rax = v7349;

    // 0x1414349f9: add rbx, rcx
    rbx = t224;

    // 0x1414349fc: sub r14, rcx
    r14 = t225;

    // 0x1414349ff: add rbx, rax
    rbx = t226;

    // 0x141434a02: sub r14, rax
    r14 = t227;

    // 0x141434a0a: add r14, rbx
    r14 = v7377;

    // 0x141434a14: mov rax, qword ptr [rbp - 0xd8]
    rax = v5560;

    // 0x141434a1b: sub rax, r11
    rax = t228;

    // 0x141434a1e: sub rax, qword ptr [rbp - 0x40]
    rax = v7418;

    // 0x141434a22: sub rax, rsi
    rax = v7426;

    // 0x141434a2f: add rdx, rax
    rdx = t229;

    // 0x141434a32: add r8, qword ptr [rbp - 0xd0]
    r8 = t230;

    // 0x141434a39: add r8, rsi
    r8 = v7452;

    // 0x141434a46: add rax, r8
    rax = t231;

    // 0x141434a49: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5542;

    // 0x141434a51: add rax, rdx
    rax = v7470;

    // 0x141434a5b: sub r10, r13
    r10 = v7140;

    // 0x141434a68: add rax, r10
    rax = t232;

    // 0x141434a6f: add r9, qword ptr [rbp - 0x130]
    r9 = t233;

    // 0x141434a76: add r9, qword ptr [rbp - 0x10]
    r9 = t234;

    // 0x141434a7a: add r9, qword ptr [rbp - 8]
    r9 = t235;

    // 0x141434a7e: add r9, qword ptr [rbp - 0x30]
    r9 = t236;

    // 0x141434a82: add r9, r12
    r9 = v7549;

    // 0x141434a85: add r9, r13
    r9 = v7557;

    // 0x141434a88: add r9, rax
    r9 = v7565;

    // 0x141434a95: add rax, r9
    rax = t237;

    // 0x141434a98: add rax, qword ptr [rbp - 0x28]
    rax = t238;

    // 0x141434a9c: mov r12, r15
    r12 = v6920;

    // 0x141434aa6: pop rbp
    rbp = v2057;

    // 0x1403d9f2a: mov rsp, r12
    rsp = v7599;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6026;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6673;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6686;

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
    r9 = v6901;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7208;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7245;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7282;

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
    rdx = v7397;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v7627;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v7627;

    // 0x140016112: imul r9, r8
    r9 = t239;

    // 0x140016116: mov r10, r9
    r10 = v7743;

    // 0x140016119: shr r10, 0x20
    r10 = t240;

    // 0x14001611d: mov rcx, r9
    rcx = v7743;

    // 0x140016120: shr rcx, 0x3c
    rcx = t241;

    // 0x140016124: shr r10, cl
    r10 = t242;

    // 0x140016127: xor r10, r9
    r10 = t243;

    // 0x14001612a: imul r10, r8
    r10 = t244;

    // 0x14001612e: xor r10, rax
    r10 = t245;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t246;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t247;

    // 0x140016155: xor rcx, rax
    rcx = t248;

    // 0x140016158: xor rcx, rdx
    rcx = t249;

    // 0x140016165: imul rax, r10
    rax = t250;

    // 0x140016170: sub rdx, rax
    rdx = t251;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t252;
    *(uint8_t*)0x7fff001fee4e = t253;
    *(uint8_t*)0x7fff001fee4d = t254;
    *(uint8_t*)0x7fff001fee4c = t255;
    *(uint8_t*)0x7fff001fee4b = t256;
    *(uint8_t*)0x7fff001fee4a = t257;
    *(uint8_t*)0x7fff001fee49 = t258;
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
    *(uint8_t*)0x7fff001fee77 = t259;
    *(uint8_t*)0x7fff001fee76 = t260;
    *(uint8_t*)0x7fff001fee75 = t261;
    *(uint8_t*)0x7fff001fee74 = t262;
    *(uint8_t*)0x7fff001fee73 = t263;
    *(uint8_t*)0x7fff001fee72 = t264;
    *(uint8_t*)0x7fff001fee71 = t265;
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
    *(uint8_t*)0x7fff001fee97 = t266;
    *(uint8_t*)0x7fff001fee96 = t267;
    *(uint8_t*)0x7fff001fee95 = t268;
    *(uint8_t*)0x7fff001fee94 = t269;
    *(uint8_t*)0x7fff001fee93 = t270;
    *(uint8_t*)0x7fff001fee92 = t271;
    *(uint8_t*)0x7fff001fee91 = t272;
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
    *(uint8_t*)0x7fff001feecf = t273;
    *(uint8_t*)0x7fff001feece = t274;
    *(uint8_t*)0x7fff001feecd = t275;
    *(uint8_t*)0x7fff001feecc = t276;
    *(uint8_t*)0x7fff001feecb = t277;
    *(uint8_t*)0x7fff001feeca = t278;
    *(uint8_t*)0x7fff001feec9 = t279;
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
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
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
    *(uint8_t*)0x7fff001fef2f = t287;
    *(uint8_t*)0x7fff001fef2e = t288;
    *(uint8_t*)0x7fff001fef2d = t289;
    *(uint8_t*)0x7fff001fef2c = t290;
    *(uint8_t*)0x7fff001fef2b = t291;
    *(uint8_t*)0x7fff001fef2a = t292;
    *(uint8_t*)0x7fff001fef29 = t293;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t294;
    *(uint8_t*)0x7fff001fef3e = t295;
    *(uint8_t*)0x7fff001fef3d = t296;
    *(uint8_t*)0x7fff001fef3c = t297;
    *(uint8_t*)0x7fff001fef3b = t298;
    *(uint8_t*)0x7fff001fef3a = t299;
    *(uint8_t*)0x7fff001fef39 = t300;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t301;
    *(uint8_t*)0x7fff001fef46 = t302;
    *(uint8_t*)0x7fff001fef45 = t303;
    *(uint8_t*)0x7fff001fef44 = t304;
    *(uint8_t*)0x7fff001fef43 = t305;
    *(uint8_t*)0x7fff001fef42 = t306;
    *(uint8_t*)0x7fff001fef41 = t307;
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
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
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
    *(uint8_t*)0x7fff001fef97 = t315;
    *(uint8_t*)0x7fff001fef96 = t316;
    *(uint8_t*)0x7fff001fef95 = t317;
    *(uint8_t*)0x7fff001fef94 = t318;
    *(uint8_t*)0x7fff001fef93 = t319;
    *(uint8_t*)0x7fff001fef92 = t320;
    *(uint8_t*)0x7fff001fef91 = t321;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t322;
    *(uint8_t*)0x7fff001fef9e = t323;
    *(uint8_t*)0x7fff001fef9d = t324;
    *(uint8_t*)0x7fff001fef9c = t325;
    *(uint8_t*)0x7fff001fef9b = t326;
    *(uint8_t*)0x7fff001fef9a = t327;
    *(uint8_t*)0x7fff001fef99 = t328;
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
    *(uint8_t*)0x7fff001fefb7 = t329;
    *(uint8_t*)0x7fff001fefb6 = t330;
    *(uint8_t*)0x7fff001fefb5 = t331;
    *(uint8_t*)0x7fff001fefb4 = t332;
    *(uint8_t*)0x7fff001fefb3 = t333;
    *(uint8_t*)0x7fff001fefb2 = t334;
    *(uint8_t*)0x7fff001fefb1 = t335;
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

    // 0x1403aea16: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a1722c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a1723d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141433ba6: push rbp
    *(uint8_t*)0x7fff001fee37 = t308;
    *(uint8_t*)0x7fff001fee36 = t309;
    *(uint8_t*)0x7fff001fee35 = t310;
    *(uint8_t*)0x7fff001fee34 = t311;
    *(uint8_t*)0x7fff001fee33 = t312;
    *(uint8_t*)0x7fff001fee32 = t313;
    *(uint8_t*)0x7fff001fee31 = t314;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141433bfb: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x92081d7c783f54;

    // 0x141433c0e: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x7e72d49edce95896;

    // 0x141433c2a: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x7e72d49edce95895;

    // 0x141433c31: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2894;

    // 0x141433c45: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2928;

    // 0x141433c76: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2996;

    // 0x141433c9e: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v2875;

    // 0x141433ca8: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3065;

    // 0x141433d0e: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xdd24ca8437f1f0d1;

    // 0x141433d15: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3182;

    // 0x141433d26: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xdd24ca8437f1f0d2;

    // 0x141433d2d: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3212;

    // 0x141433d51: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3271;

    // 0x141433d86: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3290;

    // 0x141433def: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141433df7: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141433e2f: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x2e;
    *(uint8_t*)0x7fff001fed0e = 0xd8;
    *(uint8_t*)0x7fff001fed0d = 0x22;
    *(uint8_t*)0x7fff001fed0c = 0xd5;
    *(uint8_t*)0x7fff001fed0b = 0xd1;
    *(uint8_t*)0x7fff001fed0a = 0xcf;
    *(uint8_t*)0x7fff001fed09 = 0x33;
    *(uint64_t*)0x7fff001fed08 = v3539;

    // 0x141433e67: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x1;
    *(uint8_t*)0x7fff001fed21 = 0x60;
    *(uint64_t*)0x7fff001fed20 = v3645;

    // 0x141433f0d: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t336;
    *(uint8_t*)0x7fff001fed6e = t337;
    *(uint8_t*)0x7fff001fed6d = t338;
    *(uint8_t*)0x7fff001fed6c = t339;
    *(uint8_t*)0x7fff001fed6b = t340;
    *(uint8_t*)0x7fff001fed6a = t341;
    *(uint8_t*)0x7fff001fed69 = t342;
    *(uint64_t*)0x7fff001fed68 = v3670;

    // 0x141433f53: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t343;
    *(uint8_t*)0x7fff001fedf6 = t344;
    *(uint8_t*)0x7fff001fedf5 = t345;
    *(uint8_t*)0x7fff001fedf4 = t346;
    *(uint8_t*)0x7fff001fedf3 = t347;
    *(uint8_t*)0x7fff001fedf2 = t348;
    *(uint8_t*)0x7fff001fedf1 = t349;
    *(uint64_t*)0x7fff001fedf0 = v3915;

    // 0x141433fa8: cmp r11, rcx
    *(bytes<0>*)<sym> = t350;

    // 0x141433fb9: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x141433fe5: and r11d, esi
    *(bytes<0>*)<sym> = t351;

    // 0x141433feb: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t352;
    *(uint8_t*)0x7fff001fed16 = t353;
    *(uint8_t*)0x7fff001fed15 = t354;
    *(uint8_t*)0x7fff001fed14 = t355;
    *(uint8_t*)0x7fff001fed13 = t356;
    *(uint8_t*)0x7fff001fed12 = t357;
    *(uint8_t*)0x7fff001fed11 = t358;
    *(uint64_t*)0x7fff001fed10 = v4096;

    // 0x141434074: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t359;
    *(uint8_t*)0x7fff001fed86 = t360;
    *(uint8_t*)0x7fff001fed85 = t361;
    *(uint8_t*)0x7fff001fed84 = t362;
    *(uint8_t*)0x7fff001fed83 = t363;
    *(uint8_t*)0x7fff001fed82 = t364;
    *(uint8_t*)0x7fff001fed81 = t365;
    *(uint64_t*)0x7fff001fed80 = v4057;

    // 0x1414340c4: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4354;

    // 0x14143410b: and r11d, edi
    *(bytes<0>*)<sym> = t366;

    // 0x14143410e: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t367;
    *(uint8_t*)0x7fff001fede6 = t368;
    *(uint8_t*)0x7fff001fede5 = t369;
    *(uint8_t*)0x7fff001fede4 = t370;
    *(uint8_t*)0x7fff001fede3 = t371;
    *(uint8_t*)0x7fff001fede2 = t372;
    *(uint8_t*)0x7fff001fede1 = t373;
    *(uint64_t*)0x7fff001fede0 = v4445;

    // 0x14143411c: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t374;
    *(uint8_t*)0x7fff001fed1e = t375;
    *(uint8_t*)0x7fff001fed1d = t376;
    *(uint8_t*)0x7fff001fed1c = t377;
    *(uint8_t*)0x7fff001fed1b = t378;
    *(uint8_t*)0x7fff001fed1a = t379;
    *(uint8_t*)0x7fff001fed19 = t380;
    *(uint64_t*)0x7fff001fed18 = v4474;

    // 0x1414341f8: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v4538;

    // 0x141434237: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x8a;
    *(uint8_t*)0x7fff001feda6 = 0xdf;
    *(uint8_t*)0x7fff001feda5 = 0x2c;
    *(uint8_t*)0x7fff001feda4 = 0xb0;
    *(uint8_t*)0x7fff001feda3 = 0xfb;
    *(uint8_t*)0x7fff001feda2 = 0xab;
    *(uint8_t*)0x7fff001feda1 = 0xb7;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x14143424e: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4836;

    // 0x141434267: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4864;

    // 0x14143429a: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x5d;
    *(uint8_t*)0x7fff001fed2e = 0x95;
    *(uint8_t*)0x7fff001fed2d = 0xa5;
    *(uint8_t*)0x7fff001fed2c = 0x5e;
    *(uint8_t*)0x7fff001fed2b = 0x49;
    *(uint8_t*)0x7fff001fed2a = 0x55;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4935;

    // 0x141434387: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5205;

    // 0x1414343d7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe2e19e061a5e6561;

    // 0x1414343e1: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x85;
    *(uint8_t*)0x7fff001fed66 = 0xe4;
    *(uint8_t*)0x7fff001fed65 = 0x83;
    *(uint8_t*)0x7fff001fed64 = 0x6e;
    *(uint8_t*)0x7fff001fed63 = 0x3;
    *(uint8_t*)0x7fff001fed62 = 0x3;
    *(uint8_t*)0x7fff001fed61 = 0x5b;
    *(uint64_t*)0x7fff001fed60 = v5317;

    // 0x1414343ec: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t381;
    *(uint8_t*)0x7fff001fedae = t382;
    *(uint8_t*)0x7fff001fedad = t383;
    *(uint8_t*)0x7fff001fedac = t384;
    *(uint8_t*)0x7fff001fedab = t385;
    *(uint8_t*)0x7fff001fedaa = t386;
    *(uint8_t*)0x7fff001feda9 = t387;
    *(uint64_t*)0x7fff001feda8 = v5330;

    // 0x1414343f7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t388;
    *(uint8_t*)0x7fff001fee2e = t389;
    *(uint8_t*)0x7fff001fee2d = t390;
    *(uint8_t*)0x7fff001fee2c = t391;
    *(uint8_t*)0x7fff001fee2b = t392;
    *(uint8_t*)0x7fff001fee2a = t393;
    *(uint8_t*)0x7fff001fee29 = t394;
    *(uint64_t*)0x7fff001fee28 = v5343;

    // 0x141434402: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t395;
    *(uint8_t*)0x7fff001fed7e = t396;
    *(uint8_t*)0x7fff001fed7d = t397;
    *(uint8_t*)0x7fff001fed7c = t398;
    *(uint8_t*)0x7fff001fed7b = t399;
    *(uint8_t*)0x7fff001fed7a = t400;
    *(uint8_t*)0x7fff001fed79 = t401;
    *(uint64_t*)0x7fff001fed78 = v5356;

    // 0x141434410: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t402;
    *(uint8_t*)0x7fff001fedbe = t403;
    *(uint8_t*)0x7fff001fedbd = t404;
    *(uint8_t*)0x7fff001fedbc = t405;
    *(uint8_t*)0x7fff001fedbb = t406;
    *(uint8_t*)0x7fff001fedba = t407;
    *(uint8_t*)0x7fff001fedb9 = t408;
    *(uint64_t*)0x7fff001fedb8 = v5369;

    // 0x14143441b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t409;
    *(uint8_t*)0x7fff001fed4e = t410;
    *(uint8_t*)0x7fff001fed4d = t411;
    *(uint8_t*)0x7fff001fed4c = t412;
    *(uint8_t*)0x7fff001fed4b = t413;
    *(uint8_t*)0x7fff001fed4a = t414;
    *(uint8_t*)0x7fff001fed49 = t415;
    *(uint64_t*)0x7fff001fed48 = v5382;

    // 0x141434429: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t416;
    *(uint8_t*)0x7fff001fed3e = t417;
    *(uint8_t*)0x7fff001fed3d = t418;
    *(uint8_t*)0x7fff001fed3c = t419;
    *(uint8_t*)0x7fff001fed3b = t420;
    *(uint8_t*)0x7fff001fed3a = t421;
    *(uint8_t*)0x7fff001fed39 = t422;
    *(uint64_t*)0x7fff001fed38 = v5395;

    // 0x141434437: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t423;
    *(uint8_t*)0x7fff001fed9e = t424;
    *(uint8_t*)0x7fff001fed9d = t425;
    *(uint8_t*)0x7fff001fed9c = t426;
    *(uint8_t*)0x7fff001fed9b = t427;
    *(uint8_t*)0x7fff001fed9a = t428;
    *(uint8_t*)0x7fff001fed99 = t429;
    *(uint64_t*)0x7fff001fed98 = v5408;

    // 0x141434445: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t430;
    *(uint8_t*)0x7fff001fed8e = t431;
    *(uint8_t*)0x7fff001fed8d = t432;
    *(uint8_t*)0x7fff001fed8c = t433;
    *(uint8_t*)0x7fff001fed8b = t434;
    *(uint8_t*)0x7fff001fed8a = t435;
    *(uint8_t*)0x7fff001fed89 = t436;
    *(uint64_t*)0x7fff001fed88 = v5421;

    // 0x141434453: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t437;
    *(uint8_t*)0x7fff001fed36 = t438;
    *(uint8_t*)0x7fff001fed35 = t439;
    *(uint8_t*)0x7fff001fed34 = t440;
    *(uint8_t*)0x7fff001fed33 = t441;
    *(uint8_t*)0x7fff001fed32 = t442;
    *(uint8_t*)0x7fff001fed31 = t443;
    *(uint64_t*)0x7fff001fed30 = v5434;

    // 0x14143446c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5451;

    // 0x141434485: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5468;

    // 0x14143449e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5485;

    // 0x1414344de: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x3b;
    *(uint8_t*)0x7fff001fed5e = 0xf3;
    *(uint8_t*)0x7fff001fed5d = 0x7b;
    *(uint8_t*)0x7fff001fed5c = 0x5;
    *(uint8_t*)0x7fff001fed5b = 0x69;
    *(uint8_t*)0x7fff001fed5a = 0xe5;
    *(uint8_t*)0x7fff001fed59 = 0x32;
    *(uint64_t*)0x7fff001fed58 = v5560;

    // 0x141434531: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t444;
    *(uint8_t*)0x7fff001fee0e = t445;
    *(uint8_t*)0x7fff001fee0d = t446;
    *(uint8_t*)0x7fff001fee0c = t447;
    *(uint8_t*)0x7fff001fee0b = t448;
    *(uint8_t*)0x7fff001fee0a = t449;
    *(uint8_t*)0x7fff001fee09 = t450;
    *(uint64_t*)0x7fff001fee08 = v5680;

    // 0x1414345b2: and ebx, 0x37354fd
    *(bytes<0>*)<sym> = t451;

    // 0x1414345b8: cmp rdi, r8
    *(bytes<0>*)<sym> = t452;

    // 0x1414345bb: adc r9d, 0
    *(bytes<0>*)<sym> = t453;

    // 0x1414345c2: cmp rdi, rdx
    *(bytes<0>*)<sym> = t454;

    // 0x1414345c5: sbb r9d, ebx
    *(bytes<0>*)<sym> = t455;

    // 0x1414345dd: mov qword ptr [rdi + r8], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5878;

    // 0x1414345e1: add r9d, 0x3b9aa7e
    *(bytes<0>*)<sym> = t456;

    // 0x141434603: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5789;

    // 0x14143465b: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6077;

    // 0x141434662: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5542;

    // 0x14143466c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t457;
    *(uint8_t*)0x7fff001fedfe = t458;
    *(uint8_t*)0x7fff001fedfd = t459;
    *(uint8_t*)0x7fff001fedfc = t460;
    *(uint8_t*)0x7fff001fedfb = t461;
    *(uint8_t*)0x7fff001fedfa = t462;
    *(uint8_t*)0x7fff001fedf9 = t463;
    *(uint64_t*)0x7fff001fedf8 = v6115;

    // 0x14143467a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t464;
    *(uint8_t*)0x7fff001fee2e = t465;
    *(uint8_t*)0x7fff001fee2d = t466;
    *(uint8_t*)0x7fff001fee2c = t467;
    *(uint8_t*)0x7fff001fee2b = t468;
    *(uint8_t*)0x7fff001fee2a = t469;
    *(uint8_t*)0x7fff001fee29 = t470;
    *(uint64_t*)0x7fff001fee28 = v6139;

    // 0x1414346ae: add r9d, edi
    *(bytes<0>*)<sym> = t471;

    // 0x1414346bd: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414346cb: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414346d4: cmp rsi, rcx
    *(bytes<0>*)<sym> = v6221;

    // 0x141434716: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t472;
    *(uint8_t*)0x7fff001fee26 = t473;
    *(uint8_t*)0x7fff001fee25 = t474;
    *(uint8_t*)0x7fff001fee24 = t475;
    *(uint8_t*)0x7fff001fee23 = t476;
    *(uint8_t*)0x7fff001fee22 = t477;
    *(uint8_t*)0x7fff001fee21 = t478;
    *(uint64_t*)0x7fff001fee20 = v6347;

    // 0x14143472b: or eax, r10d
    *(bytes<0>*)<sym> = t479;

    // 0x14143472e: lea edi, [r11 + r10]
    *(bytes<0>*)<sym> = t479;

    // 0x141434743: and r14d, r9d
    *(bytes<0>*)<sym> = t480;

    // 0x14143475d: lea r13d, [rsi + rcx]
    *(bytes<0>*)<sym> = t481;

    // 0x141434761: or esi, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x141434766: cmp eax, r14d
    *(bytes<0>*)<sym> = t482;

    // 0x141434770: cmp edi, r14d
    *(bytes<0>*)<sym> = t482;

    // 0x141434777: add r13d, r8d
    *(bytes<0>*)<sym> = t483;

    // 0x14143477d: and eax, r9d
    *(bytes<0>*)<sym> = t484;

    // 0x141434780: sub r13d, esi
    *(bytes<0>*)<sym> = t485;

    // 0x141434783: sub r13d, r15d
    *(bytes<0>*)<sym> = t486;

    // 0x141434786: and r9d, r13d
    *(bytes<0>*)<sym> = t487;

    // 0x14143479b: or r13d, r10d
    *(bytes<0>*)<sym> = t488;

    // 0x1414347a1: cmp r12d, eax
    *(bytes<0>*)<sym> = t489;

    // 0x1414347a8: add ecx, r8d
    *(bytes<0>*)<sym> = t490;

    // 0x1414347ae: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t491;

    // 0x1414347b8: and r12d, r8d
    *(bytes<0>*)<sym> = t492;

    // 0x1414347bb: or r12d, r14d
    *(bytes<0>*)<sym> = t493;

    // 0x1414347c0: cmp r9d, eax
    *(bytes<0>*)<sym> = t494;

    // 0x1414347cb: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t495;
    *(uint8_t*)0x7fff001fee46 = t496;
    *(uint8_t*)0x7fff001fee45 = t497;
    *(uint8_t*)0x7fff001fee44 = t498;
    *(uint8_t*)0x7fff001fee43 = t499;
    *(uint8_t*)0x7fff001fee42 = t500;
    *(uint8_t*)0x7fff001fee41 = t501;
    *(uint64_t*)0x7fff001fee40 = v6649;

    // 0x1414347ce: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t502;
    *(uint8_t*)0x7fff001fee4e = t503;
    *(uint8_t*)0x7fff001fee4d = t504;
    *(uint8_t*)0x7fff001fee4c = t505;
    *(uint8_t*)0x7fff001fee4b = t506;
    *(uint8_t*)0x7fff001fee4a = t507;
    *(uint8_t*)0x7fff001fee49 = t508;
    *(uint64_t*)0x7fff001fee48 = v6026;

    // 0x1414347d6: mov qword ptr [rax + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t509;
    *(uint8_t*)0x7fff001fee76 = t510;
    *(uint8_t*)0x7fff001fee75 = t511;
    *(uint8_t*)0x7fff001fee74 = t512;
    *(uint8_t*)0x7fff001fee73 = t513;
    *(uint8_t*)0x7fff001fee72 = t514;
    *(uint8_t*)0x7fff001fee71 = t515;
    *(uint64_t*)0x7fff001fee70 = v6673;

    // 0x1414347de: mov qword ptr [rax + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t516;
    *(uint8_t*)0x7fff001fee8e = t517;
    *(uint8_t*)0x7fff001fee8d = t518;
    *(uint8_t*)0x7fff001fee8c = t519;
    *(uint8_t*)0x7fff001fee8b = t520;
    *(uint8_t*)0x7fff001fee8a = t521;
    *(uint8_t*)0x7fff001fee89 = t522;
    *(uint64_t*)0x7fff001fee88 = v6686;

    // 0x1414347e8: add esi, r15d
    *(bytes<0>*)<sym> = t523;

    // 0x1414347eb: neg esi
    *(bytes<0>*)<sym> = t524;

    // 0x1414347ef: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t525;

    // 0x1414347f8: and eax, r15d
    *(bytes<0>*)<sym> = t526;

    // 0x1414347fb: or eax, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x1414347fd: add eax, r13d
    *(bytes<0>*)<sym> = t528;

    // 0x141434800: add r11d, r10d
    *(bytes<0>*)<sym> = t488;

    // 0x141434803: add r11d, r12d
    *(bytes<0>*)<sym> = t529;

    // 0x141434806: sub r11d, eax
    *(bytes<0>*)<sym> = t530;

    // 0x141434865: mov qword ptr [r8 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t531;
    *(uint8_t*)0x7fff001fef2e = t532;
    *(uint8_t*)0x7fff001fef2d = t533;
    *(uint8_t*)0x7fff001fef2c = t534;
    *(uint8_t*)0x7fff001fef2b = t535;
    *(uint8_t*)0x7fff001fef2a = t536;
    *(uint8_t*)0x7fff001fef29 = t537;
    *(uint64_t*)0x7fff001fef28 = v6901;

    // 0x1414348d5: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t538;
    *(uint8_t*)0x7fff001fee26 = t539;
    *(uint8_t*)0x7fff001fee25 = t540;
    *(uint8_t*)0x7fff001fee24 = t541;
    *(uint8_t*)0x7fff001fee23 = t542;
    *(uint8_t*)0x7fff001fee22 = t543;
    *(uint8_t*)0x7fff001fee21 = t544;
    *(uint64_t*)0x7fff001fee20 = v6998;

    // 0x1414348ed: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t545;
    *(uint8_t*)0x7fff001fee2e = t546;
    *(uint8_t*)0x7fff001fee2d = t547;
    *(uint8_t*)0x7fff001fee2c = t548;
    *(uint8_t*)0x7fff001fee2b = t549;
    *(uint8_t*)0x7fff001fee2a = t550;
    *(uint8_t*)0x7fff001fee29 = t551;
    *(uint64_t*)0x7fff001fee28 = v7031;

    // 0x141434909: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t552;
    *(uint8_t*)0x7fff001fee06 = t553;
    *(uint8_t*)0x7fff001fee05 = t554;
    *(uint8_t*)0x7fff001fee04 = t555;
    *(uint8_t*)0x7fff001fee03 = t556;
    *(uint8_t*)0x7fff001fee02 = t557;
    *(uint8_t*)0x7fff001fee01 = t558;
    *(uint64_t*)0x7fff001fee00 = v7066;

    // 0x141434915: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7083;

    // 0x14143497f: mov qword ptr [r15 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t559;
    *(uint8_t*)0x7fff001fef36 = t560;
    *(uint8_t*)0x7fff001fef35 = t561;
    *(uint8_t*)0x7fff001fef34 = t562;
    *(uint8_t*)0x7fff001fef33 = t563;
    *(uint8_t*)0x7fff001fef32 = t564;
    *(uint8_t*)0x7fff001fef31 = t565;
    *(uint64_t*)0x7fff001fef30 = v7208;

    // 0x1414349a2: mov qword ptr [r15 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t566;
    *(uint8_t*)0x7fff001fef46 = t567;
    *(uint8_t*)0x7fff001fef45 = t568;
    *(uint8_t*)0x7fff001fef44 = t569;
    *(uint8_t*)0x7fff001fef43 = t570;
    *(uint8_t*)0x7fff001fef42 = t571;
    *(uint8_t*)0x7fff001fef41 = t572;
    *(uint64_t*)0x7fff001fef40 = v7245;

    // 0x1414349bf: mov qword ptr [r15 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t573;
    *(uint8_t*)0x7fff001fef66 = t574;
    *(uint8_t*)0x7fff001fef65 = t575;
    *(uint8_t*)0x7fff001fef64 = t576;
    *(uint8_t*)0x7fff001fef63 = t577;
    *(uint8_t*)0x7fff001fef62 = t578;
    *(uint8_t*)0x7fff001fef61 = t579;
    *(uint64_t*)0x7fff001fef60 = v7282;

    // 0x141434a0d: mov qword ptr [r15 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t580;
    *(uint8_t*)0x7fff001fefb6 = t581;
    *(uint8_t*)0x7fff001fefb5 = t582;
    *(uint8_t*)0x7fff001fefb4 = t583;
    *(uint8_t*)0x7fff001fefb3 = t584;
    *(uint8_t*)0x7fff001fefb2 = t585;
    *(uint8_t*)0x7fff001fefb1 = t586;
    *(uint64_t*)0x7fff001fefb0 = v7397;

    // 0x141434a54: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t587;
    *(uint8_t*)0x7fff001fefde = t588;
    *(uint8_t*)0x7fff001fefdd = t589;
    *(uint8_t*)0x7fff001fefdc = t590;
    *(uint8_t*)0x7fff001fefdb = t591;
    *(uint8_t*)0x7fff001fefda = t592;
    *(uint8_t*)0x7fff001fefd9 = t593;
    *(uint64_t*)0x7fff001fefd8 = v7484;

    // 0x1403d9f2d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x1403d9f32;

    // 0x1403d9f3a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x1403d9f3e;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t594;
    *(uint8_t*)0x7fff001feff6 = t595;
    *(uint8_t*)0x7fff001feff5 = t596;
    *(uint8_t*)0x7fff001feff4 = t597;
    *(uint8_t*)0x7fff001feff3 = t598;
    *(uint8_t*)0x7fff001feff2 = t599;
    *(uint8_t*)0x7fff001feff1 = t600;
    *(uint64_t*)0x7fff001feff0 = v7647;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t601;
    *(uint8_t*)0x7fff001fefee = t602;
    *(uint8_t*)0x7fff001fefed = t603;
    *(uint8_t*)0x7fff001fefec = t604;
    *(uint8_t*)0x7fff001fefeb = t605;
    *(uint8_t*)0x7fff001fefea = t606;
    *(uint8_t*)0x7fff001fefe9 = t607;
    *(uint64_t*)0x7fff001fefe8 = v7677;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xe25d2dedf7f2fa48: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t608;
    *(uint8_t*)0xdfddb17051847b98 = t608;

    // 0xe25d2dedf7f2fa4a: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t609;
    *(uint8_t*)0xdfddb17051847b98 = t609;

    // 0xe25d2dedf7f2fa4c: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t610;
    *(uint8_t*)0xdfddb17051847b98 = t610;

    // 0xe25d2dedf7f2fa4e: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t611;
    *(uint8_t*)0xdfddb17051847b98 = t611;

    // 0xe25d2dedf7f2fa50: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t612;
    *(uint8_t*)0xdfddb17051847b98 = t612;

    // 0xe25d2dedf7f2fa52: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t613;
    *(uint8_t*)0xdfddb17051847b98 = t613;

    // 0xe25d2dedf7f2fa54: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t614;
    *(uint8_t*)0xdfddb17051847b98 = t614;

    // 0xe25d2dedf7f2fa56: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t615;
    *(uint8_t*)0xdfddb17051847b98 = t615;

    // 0xe25d2dedf7f2fa58: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t616;
    *(uint8_t*)0xdfddb17051847b98 = t616;

    // 0xe25d2dedf7f2fa5a: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t617;
    *(uint8_t*)0xdfddb17051847b98 = t617;

    // 0xe25d2dedf7f2fa5c: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t618;
    *(uint8_t*)0xdfddb17051847b98 = t618;

    // 0xe25d2dedf7f2fa5e: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t619;
    *(uint8_t*)0xdfddb17051847b98 = t619;

    // 0xe25d2dedf7f2fa60: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t620;
    *(uint8_t*)0xdfddb17051847b98 = t620;

    // 0xe25d2dedf7f2fa62: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t621;
    *(uint8_t*)0xdfddb17051847b98 = t621;

    // 0xe25d2dedf7f2fa64: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t622;
    *(uint8_t*)0xdfddb17051847b98 = t622;

    // 0xe25d2dedf7f2fa66: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t623;
    *(uint8_t*)0xdfddb17051847b98 = t623;

    // 0xe25d2dedf7f2fa68: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t624;
    *(uint8_t*)0xdfddb17051847b98 = t624;

    // 0xe25d2dedf7f2fa6a: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t625;
    *(uint8_t*)0xdfddb17051847b98 = t625;

    // 0xe25d2dedf7f2fa6c: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t626;
    *(uint8_t*)0xdfddb17051847b98 = t626;

    // 0xe25d2dedf7f2fa6e: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t627;
    *(uint8_t*)0xdfddb17051847b98 = t627;

    // 0xe25d2dedf7f2fa70: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t628;
    *(uint8_t*)0xdfddb17051847b98 = t628;

    // 0xe25d2dedf7f2fa72: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t629;
    *(uint8_t*)0xdfddb17051847b98 = t629;

    // 0xe25d2dedf7f2fa74: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t630;
    *(uint8_t*)0xdfddb17051847b98 = t630;

    // 0xe25d2dedf7f2fa76: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t631;
    *(uint8_t*)0xdfddb17051847b98 = t631;

    // 0xe25d2dedf7f2fa78: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t632;
    *(uint8_t*)0xdfddb17051847b98 = t632;

    // 0xe25d2dedf7f2fa7a: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t633;
    *(uint8_t*)0xdfddb17051847b98 = t633;

    // 0xe25d2dedf7f2fa7c: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t634;
    *(uint8_t*)0xdfddb17051847b98 = t634;

    // 0xe25d2dedf7f2fa7e: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t635;
    *(uint8_t*)0xdfddb17051847b98 = t635;

    // 0xe25d2dedf7f2fa80: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t636;
    *(uint8_t*)0xdfddb17051847b98 = t636;

    // 0xe25d2dedf7f2fa82: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t637;
    *(uint8_t*)0xdfddb17051847b98 = t637;

    // 0xe25d2dedf7f2fa84: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t638;
    *(uint8_t*)0xdfddb17051847b98 = t638;

    // 0xe25d2dedf7f2fa86: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t639;
    *(uint8_t*)0xdfddb17051847b98 = t639;

    // 0xe25d2dedf7f2fa88: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t640;
    *(uint8_t*)0xdfddb17051847b98 = t640;

    // 0xe25d2dedf7f2fa8a: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t641;
    *(uint8_t*)0xdfddb17051847b98 = t641;

    // 0xe25d2dedf7f2fa8c: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t642;
    *(uint8_t*)0xdfddb17051847b98 = t642;

    // 0xe25d2dedf7f2fa8e: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t643;
    *(uint8_t*)0xdfddb17051847b98 = t643;

    // 0xe25d2dedf7f2fa90: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t644;
    *(uint8_t*)0xdfddb17051847b98 = t644;

    // 0xe25d2dedf7f2fa92: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t645;
    *(uint8_t*)0xdfddb17051847b98 = t645;

    // 0xe25d2dedf7f2fa94: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t646;
    *(uint8_t*)0xdfddb17051847b98 = t646;

    // 0xe25d2dedf7f2fa96: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t647;
    *(uint8_t*)0xdfddb17051847b98 = t647;

    // 0xe25d2dedf7f2fa98: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t648;
    *(uint8_t*)0xdfddb17051847b98 = t648;

    // 0xe25d2dedf7f2fa9a: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t649;
    *(uint8_t*)0xdfddb17051847b98 = t649;

    // 0xe25d2dedf7f2fa9c: add byte ptr [rax], al
    *(uint8_t*)0xdfddb17051847b98 = t650;
    *(uint8_t*)0xdfddb17051847b98 = t650;
```
