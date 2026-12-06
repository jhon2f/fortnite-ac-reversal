# Devirtualized pseudocode — chain bdll_1803acab2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803acab2` |
| seed | `0x108f5732257d8b3c` |
| insns_emulated | `4327` |
| expected_insns | `1853` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6f5396d1d2df1810` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1722 |
| raw mem_writes | 6654 |
| stmts after lifting | 3706 |
| constant-only writes before fold | 2279 |
| constant-only writes after fold  | 2279 |
| byte-stores coalesced | 186 |
| stmts killed by DCE | 1314 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x54fad79fb6204fed
   rcx = 0x54fad79fb6204fed
   rdx = 0x40
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x6f5396d1d2df1812
```

## CSE common sub-expressions

```
    t1 = (v2835 & v2833)
    t2 = (0x1b0 + v2831)
    t3 = (v2844 & v2833)
    t4 = (v2853 >> 0x22)
    t5 = zext<?>(v2883)
    t6 = (v2884 << 0x22)
    t7 = (v2846 - v2949)
    t8 = (v2958 + v2905)
    t9 = concat(extract<63:8>(v2247), 0x1)
   t10 = (v3353 - v3316)
   t11 = (0x2c8 + v2855)
   t12 = (v3382 & v2833)
   t13 = (v3316 + v2949)
   t14 = zext<?>(v3403)
   t15 = (v3404 << 0x22)
   t16 = (v3384 - v2949)
   t17 = (v3666 + v3659)
   t18 = (v3710 - v3693)
   t19 = (v3693 + v2949)
   t20 = (v2855 - v2949)
   t21 = (v3950 + v3957)
   t22 = (v3976 - v3867)
   t23 = (v4000 + v3992)
   t24 = (v4038 * v3425)
   t25 = zext<?>(v4046)
   t26 = zext<?>(v4049)
   t27 = zext<?>(v4057)
   t28 = zext<?>(v4067)
   t29 = zext<?>(v4070)
   t30 = zext<?>(v4078)
   t31 = (v4081 >> 0x14)
   t32 = zext<?>(v4090)
   t33 = zext<?>(v4093)
   t34 = zext<?>(v4101)
   t35 = zext<?>(v4109)
   t36 = zext<?>(v4112)
   t37 = zext<?>(v4120)
   t38 = zext<?>(v4128)
   t39 = zext<?>(v4131)
   t40 = zext<?>(v4139)
   t41 = zext<?>(v4142)
   t42 = zext<?>(v4158)
   t43 = zext<?>(v4169)
   t44 = zext<?>(v4177)
   t45 = zext<?>(v4187)
   t46 = zext<?>(v4216)
   t47 = concat(0x0, (((~(v4256) & ~(v4260)) == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4266)
   t49 = (v4274 >> 0x28)
   t50 = zext<?>(v4283)
   t51 = zext<?>(v4291)
   t52 = zext<?>(v4299)
   t53 = zext<?>(v4307)
   t54 = zext<?>(v4315)
   t55 = concat(0x0, (((~(v4332) & ~(v4336)) == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4340)
   t57 = zext<?>(v4343)
   t58 = zext<?>(v4359)
   t59 = zext<?>(v4368)
   t60 = zext<?>(v4376)
   t61 = zext<?>(v4384)
   t62 = zext<?>(v4400)
   t63 = (v4401 << 0x15)
   t64 = (v4217 | v4411)
   t65 = zext<?>(v4427)
   t66 = concat(0x0, (((~(v4471) & ~(v4475)) == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v4486)
   t68 = concat(0x0, ((v4507 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4511)
   t70 = zext<?>(v4514)
   t71 = zext<?>(v4522)
   t72 = zext<?>(v4532)
   t73 = zext<?>(v4540)
   t74 = zext<?>(v4548)
   t75 = (v4040 >> 0x3c)
   t76 = concat(0x0, (((~(v4572) & ~(v4576)) == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4588)
   t78 = zext<?>(v4591)
   t79 = zext<?>(v4602)
   t80 = zext<?>(v4610)
   t81 = (v4618 & v4418)
   t82 = zext<?>(v4635)
   t83 = zext<?>(v4644)
   t84 = (v4636 << 0x2a)
   t85 = (v4620 | v4652)
   t86 = concat(extract<63:8>(v4592), (extract<7:0>(v4591) >> 0x3))
   t87 = concat(0x0, (((~(v4693) & ~(v4697)) == 1) ? 0x1 : 0x0))
   t88 = concat(0x0, (((v4507 == 1) ? 0x1 : 0x0) & v4483))
   t89 = concat(0x0, ((((~(v4471) & ~(v4475)) == 1) ? 0x1 : 0x0) | (((v4507 == 1) ? 0x1 : 0x0) & v4483)))
   t90 = zext<?>(v4715)
   t91 = concat(0x0, ((v4729 == 1) ? 0x1 : 0x0))
   t92 = concat(0x0, (((v4729 == 1) ? 0x1 : 0x0) & ((((~(v4471) & ~(v4475)) == 1) ? 0x1 : 0x0) | (((v4507 == 1) ? 0x1 : 0x0) & v4483))))
   t93 = concat(0x0, ((((v4729 == 1) ? 0x1 : 0x0) & ((((~(v4471) & ~(v4475)) == 1) ? 0x1 : 0x0) | (((v4507 == 1) ? 0x1 : 0x0) & v4483))) | (((~(v4693) & ~(v4697)) == 1) ? 0x1 : 0x0)))
   t94 = concat(0x0, (((((v4729 == 1) ? 0x1 : 0x0) & ((((~(v4471) & ~(v4475)) == 1) ? 0x1 : 0x0) | (((v4507 == 1) ? 0x1 : 0x0) & v4483))) | (((~(v4693) & ~(v4697)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v4591) >> 0x3)))
   t95 = zext<?>(v4755)
   t96 = (v4756 << 0x3f)
   t97 = ((extract<0:0>((v4659 >> 0x3f)) == 0) ? v4659 : (v4659 & (v4659 - 0x8000000000000000)))
   t98 = (v4766 - v4768)
   t99 = (v4770 + v4758)
  t100 = (v4872 + v3957)
  t101 = (v4879 - v4854)
  t102 = (v4925 + v4917)
  t103 = (v6430 + v3957)
  t104 = (v6437 - v6473)
  t105 = (v6527 + v6519)
  t106 = (v6543 + v6541)
  t107 = (v6545 & v6547)
  t108 = zext<?>(v6566)
  t109 = zext<?>(v6571)
  t110 = (v6582 << 0x22)
  t111 = (v6584 | v6549)
  t112 = (v6591 - v6445)
  t113 = (v6606 + v6461)
  t114 = (v6477 - v6618)
  t115 = (v6618 + v6630)
  t116 = (v7046 + v7044)
  t117 = (v7048 & v6925)
  t118 = zext<?>(v7067)
  t119 = (v7068 << 0x22)
  t120 = (v7076 | v7050)
  t121 = (v7128 - v7090)
  t122 = (v7161 - v7142)
  t123 = (v7163 + v7154)
  t124 = (v7179 - v7142)
  t125 = (v7203 + v7193)
  t126 = (v7417 ^ v7413)
  t127 = (v7419 * v7413)
  t128 = (v7430 >> 0x3c)
  t129 = (v7439 >> 0x20)
  t130 = (v7441 >> (zext<64>(extract<7:0>(v7432)) & 0x3f))
  t131 = (v7457 ^ v7455)
  t132 = (v7461 * v7455)
  t133 = (v7472 >> 0x3c)
  t134 = (v7481 >> 0x20)
  t135 = (v7483 >> (zext<64>(extract<7:0>(v7474)) & 0x3f))
  t136 = (v7448 ^ v7426)
  t137 = (v7490 ^ v7468)
  t138 = (v7504 * v7455)
  t139 = (v7497 * v7413)
  t140 = (v7511 ^ v7515)
  t141 = (v7526 ^ v7519)
  t142 = (v7537 ^ v7535)
  t143 = (v7539 * v7535)
  t144 = (v7550 >> 0x3c)
  t145 = (v7559 >> 0x20)
  t146 = (v7561 >> (zext<64>(extract<7:0>(v7552)) & 0x3f))
  t147 = (v7568 ^ v7546)
  t148 = (v7575 * v7535)
  t149 = (v7582 ^ v7515)
  t150 = (v7593 ^ v7586)
  t151 = (v7604 ^ v7602)
  t152 = (v7608 * v7602)
  t153 = (v7619 >> 0x3c)
  t154 = (v7628 >> 0x20)
  t155 = (v7630 >> (zext<64>(extract<7:0>(v7621)) & 0x3f))
  t156 = (v7595 | v7528)
  t157 = (v7637 ^ v7615)
  t158 = (v7651 * v7602)
  t159 = (v7658 ^ v7515)
  t160 = (v7669 ^ v7662)
  t161 = (v7671 | v7644)
  t162 = concat(0x0, ((v7791 == 1) ? 0x1 : 0x0))
  t163 = (v7797 ^ v7795)
  t164 = (v7799 * v7795)
  t165 = (v7810 >> 0x3c)
  t166 = (v7819 >> 0x20)
  t167 = (v7821 >> (zext<64>(extract<7:0>(v7812)) & 0x3f))
  t168 = (v7828 ^ v7806)
  t169 = (v7835 * v7795)
  t170 = (v7842 ^ v7515)
  t171 = (v7853 - v7872)
  t172 = (v7935 + v7885)
  t173 = (v8968 * v8964)
  t174 = (v8974 * v8966)
  t175 = (v8985 * v8966)
  t176 = (v8991 * v8966)
  t177 = (v8966 * v8997)
  t178 = (v8999 + v9027)
  t179 = (v9017 - v9027)
  t180 = (v9027 + v9049)
  t181 = (v8981 - v9053)
  t182 = (v8987 - v9053)
  t183 = (v8993 - v9053)
  t184 = (v9049 + v9031)
  t185 = (v9197 - v9199)
  t186 = (v9199 + v9209)
  t187 = (v9219 - v9226)
  t188 = (v9242 + v9234)
  t189 = -(v9256)
  t190 = -(v9264)
  t191 = -(v9503)
  t192 = (v9515 + v9503)
  t193 = (v9614 - v9652)
  t194 = (v9654 + v9645)
  t195 = (v9515 + v9670)
  t196 = -(v9674)
  t197 = (v9690 - v9503)
  t198 = (v9700 + v9692)
  t199 = (v9718 * v9503)
  t200 = (v9670 + v9652)
  t201 = (v9720 + v9736)
  t202 = (v11208 - v11140)
  t203 = (v11473 - v11397)
  t204 = (v11501 * v11503)
  t205 = (v11503 - v11509)
  t206 = (v11637 * v11617)
  t207 = (v11505 - v11509)
  t208 = (v12079 + v2855)
  t209 = (v12081 + v12072)
  t210 = (v12314 + v7853)
  t211 = (v12713 * v12711)
  t212 = (v12719 >> 0x20)
  t213 = (v12728 >> 0x3c)
  t214 = (v12721 >> (zext<64>(extract<7:0>(v12730)) & 0x3f))
  t215 = (v12715 ^ v12737)
  t216 = (v12752 * v12711)
  t217 = (v12759 ^ v12709)
  t218 = (v12776 * v12763)
  t219 = (v12782 ^ v12778)
  t220 = (v12772 * v12763)
  t221 = (v12709 ^ v12770)
  t222 = (v12804 ^ v12800)
  t223 = (v12774 * v12763)
  t224 = (v12822 - v12818)
  t225 = extract<63:56>(v2059)
  t226 = extract<55:48>(v2059)
  t227 = extract<47:40>(v2059)
  t228 = extract<39:32>(v2059)
  t229 = extract<31:24>(v2059)
  t230 = extract<23:16>(v2059)
  t231 = extract<15:8>(v2059)
  t232 = extract<63:56>(v2050)
  t233 = extract<55:48>(v2050)
  t234 = extract<47:40>(v2050)
  t235 = extract<39:32>(v2050)
  t236 = extract<31:24>(v2050)
  t237 = extract<23:16>(v2050)
  t238 = extract<15:8>(v2050)
  t239 = extract<63:56>(v2056)
  t240 = extract<55:48>(v2056)
  t241 = extract<47:40>(v2056)
  t242 = extract<39:32>(v2056)
  t243 = extract<31:24>(v2056)
  t244 = extract<23:16>(v2056)
  t245 = extract<15:8>(v2056)
  t246 = extract<63:56>(v2048)
  t247 = extract<55:48>(v2048)
  t248 = extract<47:40>(v2048)
  t249 = extract<39:32>(v2048)
  t250 = extract<31:24>(v2048)
  t251 = extract<23:16>(v2048)
  t252 = extract<15:8>(v2048)
  t253 = extract<63:56>(v2049)
  t254 = extract<55:48>(v2049)
  t255 = extract<47:40>(v2049)
  t256 = extract<39:32>(v2049)
  t257 = extract<31:24>(v2049)
  t258 = extract<23:16>(v2049)
  t259 = extract<15:8>(v2049)
  t260 = extract<63:56>(v2055)
  t261 = extract<55:48>(v2055)
  t262 = extract<47:40>(v2055)
  t263 = extract<39:32>(v2055)
  t264 = extract<31:24>(v2055)
  t265 = extract<23:16>(v2055)
  t266 = extract<15:8>(v2055)
  t267 = extract<63:56>(v2054)
  t268 = extract<55:48>(v2054)
  t269 = extract<47:40>(v2054)
  t270 = extract<39:32>(v2054)
  t271 = extract<31:24>(v2054)
  t272 = extract<23:16>(v2054)
  t273 = extract<15:8>(v2054)
  t274 = extract<63:56>(v2051)
  t275 = extract<55:48>(v2051)
  t276 = extract<47:40>(v2051)
  t277 = extract<39:32>(v2051)
  t278 = extract<31:24>(v2051)
  t279 = extract<23:16>(v2051)
  t280 = extract<15:8>(v2051)
  t281 = extract<63:56>(v2247)
  t282 = extract<55:48>(v2247)
  t283 = extract<47:40>(v2247)
  t284 = extract<39:32>(v2247)
  t285 = extract<31:24>(v2247)
  t286 = extract<23:16>(v2247)
  t287 = extract<15:8>(v2247)
  t288 = extract<63:56>(v2058)
  t289 = extract<55:48>(v2058)
  t290 = extract<47:40>(v2058)
  t291 = extract<39:32>(v2058)
  t292 = extract<31:24>(v2058)
  t293 = extract<23:16>(v2058)
  t294 = extract<15:8>(v2058)
  t295 = extract<63:56>(v2053)
  t296 = extract<55:48>(v2053)
  t297 = extract<47:40>(v2053)
  t298 = extract<39:32>(v2053)
  t299 = extract<31:24>(v2053)
  t300 = extract<23:16>(v2053)
  t301 = extract<15:8>(v2053)
  t302 = extract<63:56>(v2057)
  t303 = extract<55:48>(v2057)
  t304 = extract<47:40>(v2057)
  t305 = extract<39:32>(v2057)
  t306 = extract<31:24>(v2057)
  t307 = extract<23:16>(v2057)
  t308 = extract<15:8>(v2057)
  t309 = extract<63:56>(v2857)
  t310 = extract<55:48>(v2857)
  t311 = extract<47:40>(v2857)
  t312 = extract<39:32>(v2857)
  t313 = extract<31:24>(v2857)
  t314 = extract<23:16>(v2857)
  t315 = extract<15:8>(v2857)
  t316 = (v2846 - v2837)
  t317 = (extract<31:0>(v2857) + zext<?>(v2877))
  t318 = extract<63:56>(v2855)
  t319 = extract<55:48>(v2855)
  t320 = extract<47:40>(v2855)
  t321 = extract<39:32>(v2855)
  t322 = extract<31:24>(v2855)
  t323 = extract<23:16>(v2855)
  t324 = extract<15:8>(v2855)
  t325 = (v3384 - v2837)
  t326 = (extract<31:0>(v3401) + zext<?>(v3393))
  t327 = extract<63:56>(v3425)
  t328 = extract<55:48>(v3425)
  t329 = extract<47:40>(v3425)
  t330 = extract<39:32>(v3425)
  t331 = extract<31:24>(v3425)
  t332 = extract<23:16>(v3425)
  t333 = extract<15:8>(v3425)
  t334 = extract<63:56>(v3438)
  t335 = extract<55:48>(v3438)
  t336 = extract<47:40>(v3438)
  t337 = extract<39:32>(v3438)
  t338 = extract<31:24>(v3438)
  t339 = extract<23:16>(v3438)
  t340 = extract<15:8>(v3438)
  t341 = extract<63:56>(v3490)
  t342 = extract<55:48>(v3490)
  t343 = extract<47:40>(v3490)
  t344 = extract<39:32>(v3490)
  t345 = extract<31:24>(v3490)
  t346 = extract<23:16>(v3490)
  t347 = extract<15:8>(v3490)
  t348 = extract<63:56>(v3503)
  t349 = extract<55:48>(v3503)
  t350 = extract<47:40>(v3503)
  t351 = extract<39:32>(v3503)
  t352 = extract<31:24>(v3503)
  t353 = extract<23:16>(v3503)
  t354 = extract<15:8>(v3503)
  t355 = extract<63:56>(v3516)
  t356 = extract<55:48>(v3516)
  t357 = extract<47:40>(v3516)
  t358 = extract<39:32>(v3516)
  t359 = extract<31:24>(v3516)
  t360 = extract<23:16>(v3516)
  t361 = extract<15:8>(v3516)
  t362 = extract<63:56>(v3529)
  t363 = extract<55:48>(v3529)
  t364 = extract<47:40>(v3529)
  t365 = extract<39:32>(v3529)
  t366 = extract<31:24>(v3529)
  t367 = extract<23:16>(v3529)
  t368 = extract<15:8>(v3529)
  t369 = extract<63:56>(v3542)
  t370 = extract<55:48>(v3542)
  t371 = extract<47:40>(v3542)
  t372 = extract<39:32>(v3542)
  t373 = extract<31:24>(v3542)
  t374 = extract<23:16>(v3542)
  t375 = extract<15:8>(v3542)
  t376 = extract<63:56>(v3555)
  t377 = extract<55:48>(v3555)
  t378 = extract<47:40>(v3555)
  t379 = extract<39:32>(v3555)
  t380 = extract<31:24>(v3555)
  t381 = extract<23:16>(v3555)
  t382 = extract<15:8>(v3555)
  t383 = extract<63:56>(v3568)
  t384 = extract<55:48>(v3568)
  t385 = extract<47:40>(v3568)
  t386 = extract<39:32>(v3568)
  t387 = extract<31:24>(v3568)
  t388 = extract<23:16>(v3568)
  t389 = extract<15:8>(v3568)
  t390 = extract<63:56>(v3581)
  t391 = extract<55:48>(v3581)
  t392 = extract<47:40>(v3581)
  t393 = extract<39:32>(v3581)
  t394 = extract<31:24>(v3581)
  t395 = extract<23:16>(v3581)
  t396 = extract<15:8>(v3581)
  t397 = extract<63:56>(v3957)
  t398 = extract<55:48>(v3957)
  t399 = extract<47:40>(v3957)
  t400 = extract<39:32>(v3957)
  t401 = extract<31:24>(v3957)
  t402 = extract<23:16>(v3957)
  t403 = extract<15:8>(v3957)
  t404 = extract<31:0>(v4040)
  t405 = (v4046 & 0x3ff)
  t406 = (v4049 << 0x2)
  t407 = (v4067 & 0x3fc00)
  t408 = extract<31:0>((v4058 + (v4071 * 0x4)))
  t409 = extract<31:0>(v4083)
  t410 = (v4090 & 0x3ff)
  t411 = (v4093 << 0x2)
  t412 = (v4109 >> 0x12)
  t413 = (v4112 & 0x3)
  t414 = (v4128 & 0x3fc00)
  t415 = extract<31:0>((v4102 + (v4132 * 0x4)))
  t416 = (v4120 | v4139)
  t417 = (v4078 - v4057)
  t418 = (v4142 + zext<?>(v4152))
  t419 = (v4158 << 0x14)
  t420 = (v4169 | v4078)
  t421 = (v4158 & 0xfffff)
  t422 = (v4177 & 0x1fffff)
  t423 = -(v4216)
  t424 = (v4187 >> 0x1)
  t425 = (0x3ff & extract<31:0>(v4276))
  t426 = (v4283 << 0x2)
  t427 = (extract<31:0>(v4083) >> 0x12)
  t428 = (v4299 & 0x3)
  t429 = (0x3fc00 & extract<31:0>(v4276))
  t430 = (v4101 - v4139)
  t431 = extract<31:0>((v4292 + (v4316 * 0x4)))
  t432 = (v4307 | v4340)
  t433 = (v4187 - v4139)
  t434 = ((v4343 + extract<31:0>(v4338)) + zext<?>(v4353))
  t435 = (0xfffff & v4359)
  t436 = (v4359 << 0x13)
  t437 = (v4376 | v4266)
  t438 = (v4384 + extract<31:0>(v4262))
  t439 = (v4400 & 0x1fffff)
  t440 = -(v4427)
  t441 = extract<31:0>(v4262)
  t442 = (v4486 & 0x1fffff)
  t443 = extract<31:0>(v4509)
  t444 = (v4511 & extract<31:0>(v4262))
  t445 = (v4514 | extract<31:0>(v4477))
  t446 = (v4368 >> 0x2)
  t447 = (extract<31:0>(v4276) >> 0x12)
  t448 = (v4540 & 0x3)
  t449 = (v4291 - v4340)
  t450 = (v4368 - v4340)
  t451 = extract<31:0>((v4549 + (v4556 * 0x4)))
  t452 = ((extract<31:0>(v4578) + v4588) + zext<?>(v4582))
  t453 = (v4591 << 0x12)
  t454 = (v4602 | v4532)
  t455 = (v4610 + v4522)
  t456 = (0x1fffff & v4635)
  t457 = -(v4644)
  t458 = (v4715 & 0x1fffff)
  t459 = (((((v4729 == 1) ? 0x1 : 0x0) & ((((~(v4471) & ~(v4475)) == 1) ? 0x1 : 0x0) | (((v4507 == 1) ? 0x1 : 0x0) & v4483))) | (((~(v4693) & ~(v4697)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v4591) >> 0x3))
  t460 = zext<?>(v4754)
  t461 = (v6549 - v6541)
  t462 = extract<31:0>(v6564)
  t463 = (v6566 + zext<?>(v6558))
  t464 = extract<63:56>(v6632)
  t465 = extract<55:48>(v6632)
  t466 = extract<47:40>(v6632)
  t467 = extract<39:32>(v6632)
  t468 = extract<31:24>(v6632)
  t469 = extract<23:16>(v6632)
  t470 = extract<15:8>(v6632)
  t471 = (v7050 - v7044)
  t472 = (extract<31:0>(v7065) + zext<?>(v7059))
  t473 = extract<63:56>(v7255)
  t474 = extract<55:48>(v7255)
  t475 = extract<47:40>(v7255)
  t476 = extract<39:32>(v7255)
  t477 = extract<31:24>(v7255)
  t478 = extract<23:16>(v7255)
  t479 = extract<15:8>(v7255)
  t480 = extract<63:56>(v7853)
  t481 = extract<55:48>(v7853)
  t482 = extract<47:40>(v7853)
  t483 = extract<39:32>(v7853)
  t484 = extract<31:24>(v7853)
  t485 = extract<23:16>(v7853)
  t486 = extract<15:8>(v7853)
  t487 = extract<63:56>(v9178)
  t488 = extract<55:48>(v9178)
  t489 = extract<47:40>(v9178)
  t490 = extract<39:32>(v9178)
  t491 = extract<31:24>(v9178)
  t492 = extract<23:16>(v9178)
  t493 = extract<15:8>(v9178)
  t494 = extract<63:56>(v9359)
  t495 = extract<55:48>(v9359)
  t496 = extract<47:40>(v9359)
  t497 = extract<39:32>(v9359)
  t498 = extract<31:24>(v9359)
  t499 = extract<23:16>(v9359)
  t500 = extract<15:8>(v9359)
  t501 = extract<63:56>(v10850)
  t502 = extract<55:48>(v10850)
  t503 = extract<47:40>(v10850)
  t504 = extract<39:32>(v10850)
  t505 = extract<31:24>(v10850)
  t506 = extract<23:16>(v10850)
  t507 = extract<15:8>(v10850)
  t508 = extract<63:56>(v10863)
  t509 = extract<55:48>(v10863)
  t510 = extract<47:40>(v10863)
  t511 = extract<39:32>(v10863)
  t512 = extract<31:24>(v10863)
  t513 = extract<23:16>(v10863)
  t514 = extract<15:8>(v10863)
  t515 = extract<63:56>(v9822)
  t516 = extract<55:48>(v9822)
  t517 = extract<47:40>(v9822)
  t518 = extract<39:32>(v9822)
  t519 = extract<31:24>(v9822)
  t520 = extract<23:16>(v9822)
  t521 = extract<15:8>(v9822)
  t522 = extract<63:56>(v11596)
  t523 = extract<55:48>(v11596)
  t524 = extract<47:40>(v11596)
  t525 = extract<39:32>(v11596)
  t526 = extract<31:24>(v11596)
  t527 = extract<23:16>(v11596)
  t528 = extract<15:8>(v11596)
  t529 = extract<63:56>(v11670)
  t530 = extract<55:48>(v11670)
  t531 = extract<47:40>(v11670)
  t532 = extract<39:32>(v11670)
  t533 = extract<31:24>(v11670)
  t534 = extract<23:16>(v11670)
  t535 = extract<15:8>(v11670)
  t536 = extract<63:56>(v12599)
  t537 = extract<55:48>(v12599)
  t538 = extract<47:40>(v12599)
  t539 = extract<39:32>(v12599)
  t540 = extract<31:24>(v12599)
  t541 = extract<23:16>(v12599)
  t542 = extract<15:8>(v12599)
  t543 = (v12615 - v12784)
  t544 = extract<7:0>(v12811)
  t545 = (0x2 * extract<7:0>(v12811))
  t546 = (0x3 * extract<7:0>(v12811))
  t547 = (0x4 * extract<7:0>(v12811))
  t548 = (0x5 * extract<7:0>(v12811))
  t549 = (0x6 * extract<7:0>(v12811))
  t550 = (0x7 * extract<7:0>(v12811))
  t551 = (0x8 * extract<7:0>(v12811))
  t552 = (0x9 * extract<7:0>(v12811))
  t553 = (0xa * extract<7:0>(v12811))
  t554 = (0xb * extract<7:0>(v12811))
  t555 = (0xc * extract<7:0>(v12811))
  t556 = (0xd * extract<7:0>(v12811))
  t557 = (0xe * extract<7:0>(v12811))
  t558 = (0xf * extract<7:0>(v12811))
  t559 = (0x10 * extract<7:0>(v12811))
  t560 = (0x11 * extract<7:0>(v12811))
  t561 = (0x12 * extract<7:0>(v12811))
  t562 = (0x13 * extract<7:0>(v12811))
  t563 = (0x14 * extract<7:0>(v12811))
  t564 = (0x15 * extract<7:0>(v12811))
  t565 = (0x16 * extract<7:0>(v12811))
  t566 = (0x17 * extract<7:0>(v12811))
  t567 = (0x18 * extract<7:0>(v12811))
  t568 = (0x19 * extract<7:0>(v12811))
  t569 = (0x1a * extract<7:0>(v12811))
  t570 = (0x1b * extract<7:0>(v12811))
  t571 = (0x1c * extract<7:0>(v12811))
  t572 = (0x1d * extract<7:0>(v12811))
  t573 = (0x1e * extract<7:0>(v12811))
  t574 = (0x1f * extract<7:0>(v12811))
  t575 = (0x20 * extract<7:0>(v12811))
  t576 = (0x21 * extract<7:0>(v12811))
  t577 = (0x22 * extract<7:0>(v12811))
  t578 = (0x23 * extract<7:0>(v12811))
  t579 = (0x24 * extract<7:0>(v12811))
  t580 = (0x25 * extract<7:0>(v12811))
  t581 = (0x26 * extract<7:0>(v12811))
  t582 = (0x27 * extract<7:0>(v12811))
  t583 = (0x28 * extract<7:0>(v12811))
  t584 = (0x29 * extract<7:0>(v12811))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fddb02: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18111f3ed: mov rbp, rsp
    rbp = v2809;

    // 0x18111f3f7: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18111f409: mov rax, rcx
    rax = v2831;

    // 0x18111f40c: and rax, r13
    rax = t1;

    // 0x18111f40f: lea rdx, [rcx + 0x1b0]
    rdx = t2;

    // 0x18111f416: and rdx, r13
    rdx = t3;

    // 0x18111f419: mov rdi, rcx
    rdi = v2831;

    // 0x18111f41c: mov r14, rcx
    r14 = v2831;

    // 0x18111f41f: shr rdi, 0x22
    rdi = t4;

    // 0x18111f42a: adc edi, 0
    rdi = t5;

    // 0x18111f42d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18111f43c: shl rdi, 0x22
    rdi = t6;

    // 0x18111f44d: mov r9, rcx
    r9 = v2912;

    // 0x18111f450: mov r10, rcx
    r10 = v2912;

    // 0x18111f453: xor r9, r8
    r9 = v2914;

    // 0x18111f45a: mov rcx, r9
    rcx = v2927;

    // 0x18111f461: mov rsi, r9
    rsi = v2927;

    // 0x18111f472: sub rdx, r11
    rdx = t7;

    // 0x18111f475: add rdx, rdi
    rdx = t8;

    // 0x18111f489: mov r8, r10
    r8 = v2918;

    // 0x18111f48c: xor r8, rdi
    r8 = v2985;

    // 0x18111f493: mov rcx, r8
    rcx = v2996;

    // 0x18111f49a: mov r9, r8
    r9 = v2996;

    // 0x18111f4c8: sete bl
    rbx = t9;

    // 0x18111f4d8: mov rdi, r10
    rdi = v2918;

    // 0x18111f4db: mov r15, r10
    r15 = v2918;

    // 0x18111f4e5: xor rdi, rsi
    rdi = v3079;

    // 0x18111f4ec: mov rcx, rdi
    rcx = v3103;

    // 0x18111f4f3: mov r8, rdi
    r8 = v3103;

    // 0x18111f504: mov r10, r9
    r10 = v3032;

    // 0x18111f53a: mov rdi, r15
    rdi = v3083;

    // 0x18111f53d: xor rdi, rsi
    rdi = v3199;

    // 0x18111f544: mov rcx, rdi
    rcx = v3210;

    // 0x18111f54b: mov r8, rdi
    r8 = v3210;

    // 0x18111f592: imul rdx, rcx
    rdx = v2966;

    // 0x18111f596: mov r8, rcx
    r8 = v3309;

    // 0x18111f599: mov r10, qword ptr [r12 + 0x1b0]
    r10 = v2770;

    // 0x18111f5be: mov rsi, rcx
    rsi = v3345;

    // 0x18111f5c1: mov rbx, rcx
    rbx = v3345;

    // 0x18111f5c4: sub rsi, rdx
    rsi = t10;

    // 0x18111f5cb: mov r15, rdi
    r15 = v3341;

    // 0x18111f5d5: lea rcx, [r14 + 0x2c8]
    rcx = t11;

    // 0x18111f5dc: and rcx, r13
    rcx = t12;

    // 0x18111f5e2: lea rax, [rdx + r11]
    rax = t13;

    // 0x18111f5e6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2857;

    // 0x18111f5ea: adc edx, 0
    rdx = t14;

    // 0x18111f5ed: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x18111f5f8: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x18111f604: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x18111f610: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x18111f634: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x18111f640: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x18111f64f: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x18111f65e: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x18111f66d: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x18111f67c: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x18111f68b: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x18111f69a: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x18111f6c7: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x18111f6d6: mov rdi, qword ptr [r12 + 0x1a8]
    rdi = v2755;

    // 0x18111f6ec: shl rdx, 0x22
    rdx = t15;

    // 0x18111f6f0: sub rcx, r11
    rcx = t16;

    // 0x18111f6f3: add rcx, rdx
    rcx = t17;

    // 0x18111f6fa: imul rcx, r8
    rcx = v3674;

    // 0x18111f6fe: mov rdx, rbx
    rdx = v3355;

    // 0x18111f705: mov rax, rbx
    rax = v3355;

    // 0x18111f708: sub rax, rcx
    rax = t18;

    // 0x18111f70b: add rcx, r11
    rcx = t19;

    // 0x18111f721: mov rsi, rcx
    rsi = v3743;

    // 0x18111f735: mov rdi, rcx
    rdi = v3743;

    // 0x18111f74f: or rcx, rax
    rcx = v3778;

    // 0x18111f763: imul rcx, r8
    rcx = v3848;

    // 0x18111f772: add rax, rdx
    rax = v3883;

    // 0x18111f7ae: sub r14, r11
    r14 = t20;

    // 0x18111f7b5: add rsi, r14
    rsi = t21;

    // 0x18111f7b8: sub rsi, rcx
    rsi = t22;

    // 0x18111f7bb: sub rsi, rdx
    rsi = v3984;

    // 0x18111f7c8: add rcx, rsi
    rcx = t23;

    // 0x18111f7f0: imul r8, r9
    r8 = t24;

    // 0x18111f7fa: mov eax, r8d
    rax = t25;

    // 0x18111f7fd: and eax, r14d
    rax = t26;

    // 0x18111f800: shl eax, 2
    rax = t27;

    // 0x18111f809: mov ecx, r8d
    rcx = t28;

    // 0x18111f80c: and ecx, r9d
    rcx = t29;

    // 0x18111f80f: lea ecx, [rax + rcx*4]
    rcx = t30;

    // 0x18111f812: mov r10, r8
    r10 = v4040;

    // 0x18111f815: shr r10, 0x14
    r10 = t31;

    // 0x18111f819: mov ebx, r10d
    rbx = t32;

    // 0x18111f81c: and ebx, r14d
    rbx = t33;

    // 0x18111f81f: shl ebx, 2
    rbx = t34;

    // 0x18111f822: mov esi, r8d
    rsi = t35;

    // 0x18111f825: shr esi, 0x12
    rsi = t36;

    // 0x18111f828: and esi, 3
    rsi = t37;

    // 0x18111f82b: mov edi, r10d
    rdi = t38;

    // 0x18111f82e: and edi, r9d
    rdi = t39;

    // 0x18111f831: lea r13d, [rbx + rdi*4]
    r13 = t40;

    // 0x18111f835: or esi, r13d
    rsi = t41;

    // 0x18111f83a: adc esi, 0
    rsi = t42;

    // 0x18111f83d: mov edi, esi
    rdi = t42;

    // 0x18111f83f: shl esi, 0x14
    rsi = t43;

    // 0x18111f842: or esi, ecx
    rsi = t44;

    // 0x18111f84a: and edi, r15d
    rdi = t45;

    // 0x18111f84d: mov rcx, rdx
    rcx = v4014;

    // 0x18111f857: add esi, ecx
    rsi = t44;

    // 0x18111f859: and esi, r11d
    rsi = t46;

    // 0x18111f86e: seta r11b
    r11 = t47;

    // 0x18111f872: mov edx, edi
    rdx = t45;

    // 0x18111f874: shr edx, 1
    rdx = t48;

    // 0x18111f876: mov r12, r8
    r12 = v4040;

    // 0x18111f879: shr r12, 0x28
    r12 = t49;

    // 0x18111f87d: and r14d, r12d
    r14 = t50;

    // 0x18111f880: shl r14d, 2
    r14 = t51;

    // 0x18111f884: shr r10d, 0x12
    r10 = t52;

    // 0x18111f888: and r10d, 3
    r10 = t53;

    // 0x18111f88c: and r9d, r12d
    r9 = t54;

    // 0x18111f894: seta al
    rax = t55;

    // 0x18111f897: lea ebx, [r14 + r9*4]
    rbx = t56;

    // 0x18111f89b: or r10d, ebx
    r10 = t57;

    // 0x18111f8a1: adc r10d, eax
    r10 = t58;

    // 0x18111f8a4: and r15d, r10d
    r15 = t59;

    // 0x18111f8a7: shl r10d, 0x13
    r10 = t60;

    // 0x18111f8ab: or r10d, edx
    r10 = t61;

    // 0x18111f8ae: add ecx, r10d
    rcx = t61;

    // 0x18111f8b1: add ecx, r11d
    rcx = t62;

    // 0x18111f8b4: mov edx, ecx
    rdx = t62;

    // 0x18111f8b6: shl rcx, 0x15
    rcx = t63;

    // 0x18111f8ba: or rsi, rcx
    rsi = t64;

    // 0x18111f8c2: and edx, ecx
    rdx = t65;

    // 0x18111f8c4: mov rax, qword ptr [rbp - 0xb0]
    rax = v4014;

    // 0x18111f8e1: seta dil
    rdi = t66;

    // 0x18111f8e9: add r10d, r11d
    r10 = t67;

    // 0x18111f8f5: sete dl
    rdx = t68;

    // 0x18111f8f8: mov r10d, edx
    r10 = t69;

    // 0x18111f8fb: and r10d, r11d
    r10 = t70;

    // 0x18111f8fe: or r10d, edi
    r10 = t71;

    // 0x18111f901: mov r9d, r15d
    r9 = t59;

    // 0x18111f904: shr r9d, 2
    r9 = t72;

    // 0x18111f908: shr r12d, 0x12
    r12 = t73;

    // 0x18111f90c: and r12d, 3
    r12 = t74;

    // 0x18111f910: shr r8, 0x3c
    r8 = t75;

    // 0x18111f919: seta cl
    rcx = t76;

    // 0x18111f91f: lea ebx, [r12 + r8*4]
    rbx = t77;

    // 0x18111f923: adc ecx, ebx
    rcx = t78;

    // 0x18111f925: mov ebx, ecx
    rbx = t78;

    // 0x18111f927: shl ebx, 0x12
    rbx = t79;

    // 0x18111f92a: or ebx, r9d
    rbx = t80;

    // 0x18111f937: and r8, rsi
    r8 = t81;

    // 0x18111f93a: add eax, ebx
    rax = t80;

    // 0x18111f93c: add eax, r10d
    rax = t82;

    // 0x18111f93f: and r13d, eax
    r13 = t83;

    // 0x18111f942: shl rax, 0x2a
    rax = t84;

    // 0x18111f946: or r8, rax
    r8 = t85;

    // 0x18111f949: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4014;

    // 0x18111f950: mov rax, r11
    rax = v4666;

    // 0x18111f957: shr cl, 3
    rcx = t86;

    // 0x18111f95a: xor cl, al
    rcx = t86;

    // 0x18111f960: seta al
    rax = t87;

    // 0x18111f963: and dl, byte ptr [rbp - 0x60]
    rdx = t88;

    // 0x18111f966: or dil, dl
    rdi = t89;

    // 0x18111f969: add ebx, r10d
    rbx = t90;

    // 0x18111f972: sete dl
    rdx = t91;

    // 0x18111f975: and dl, dil
    rdx = t92;

    // 0x18111f978: or dl, al
    rdx = t93;

    // 0x18111f97a: xor dl, cl
    rdx = t94;

    // 0x18111f97c: movzx eax, dl
    rax = t95;

    // 0x18111f97f: shl rax, 0x3f
    rax = t96;

    // 0x18111f983: btr r8, 0x3f
    r8 = t97;

    // 0x18111f98f: sub r8, rbx
    r8 = t98;

    // 0x18111f992: add r8, rax
    r8 = t99;

    // 0x18111f995: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3935;

    // 0x18111f99d: mov rax, qword ptr [rbp - 0x10]
    rax = v3743;

    // 0x18111f9b6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3787;

    // 0x18111f9ce: add rax, rcx
    rax = v4838;

    // 0x18111f9d1: imul rax, qword ptr [rbp - 0x18]
    rax = v4846;

    // 0x18111f9d6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3355;

    // 0x18111f9e7: mov r13, qword ptr [rbp - 0x58]
    r13 = v3322;

    // 0x18111f9ee: add rdx, qword ptr [rbp - 0x30]
    rdx = t100;

    // 0x18111f9f2: sub rdx, rax
    rdx = t101;

    // 0x18111f9f8: mov r10, qword ptr [rbp - 0x118]
    r10 = v3369;

    // 0x18111fa03: add rax, rcx
    rax = v4895;

    // 0x18111fa06: sub rdx, rcx
    rdx = v4887;

    // 0x18111fa13: add rcx, rdx
    rcx = t102;

    // 0x18111fa30: mov rbx, r11
    rbx = v4666;

    // 0x18111fa33: sub rdi, r11
    rdi = v4836;

    // 0x18111fa36: mov rax, qword ptr [rbp - 0x178]
    rax = v3283;

    // 0x18111fa3d: or rax, qword ptr [rbp - 0xc0]
    rax = v3180;

    // 0x18111fa4b: or rax, qword ptr [rbp - 0x180]
    rax = v3060;

    // 0x18111fa52: mov r11, rax
    r11 = v4995;

    // 0x18111fa59: mov rax, rbx
    rax = v4965;

    // 0x18111fa5f: mov rsi, rax
    rsi = v5017;

    // 0x18111fa62: mov rax, rdx
    rax = v4952;

    // 0x18111fa6b: mov rcx, rbx
    rcx = v4965;

    // 0x18111fa6e: sub rcx, rdx
    rcx = v5043;

    // 0x18111fa71: mov r12, rbx
    r12 = v4965;

    // 0x18111fa99: or r12, rcx
    r12 = v5080;

    // 0x18111faa6: mov r8, r12
    r8 = v5134;

    // 0x18111faa9: xor r8, rax
    r8 = v5141;

    // 0x18111fab0: mov rcx, r8
    rcx = v5152;

    // 0x18111fab7: mov rdx, r8
    rdx = v5152;

    // 0x18111fad2: mov r9, r12
    r9 = v5134;

    // 0x18111fad5: xor r9, r8
    r9 = v5192;

    // 0x18111fadc: mov rcx, r9
    rcx = v5203;

    // 0x18111fae3: mov rax, r9
    rax = v5203;

    // 0x18111fb24: mov r8, r12
    r8 = v5134;

    // 0x18111fb27: xor r8, rdx
    r8 = v5286;

    // 0x18111fb2e: mov rcx, r8
    rcx = v5297;

    // 0x18111fb35: mov r9, r8
    r9 = v5297;

    // 0x18111fb6d: mov r15, rdx
    r15 = v5392;

    // 0x18111fb81: mov r8, r12
    r8 = v5134;

    // 0x18111fb84: xor r8, rdx
    r8 = v5407;

    // 0x18111fb8b: mov rcx, r8
    rcx = v5418;

    // 0x18111fb92: mov r9, r8
    r9 = v5418;

    // 0x18111fbfc: or rcx, r11
    rcx = v5543;

    // 0x18111fbff: imul rdi, rcx
    rdi = v4967;

    // 0x18111fc0a: mov rdx, rax
    rdx = v5572;

    // 0x18111fc0d: mov r9, rbx
    r9 = v4965;

    // 0x18111fc10: sub rdx, rbx
    rdx = v5574;

    // 0x18111fc16: add rdi, rbx
    rdi = v5568;

    // 0x18111fc19: mov rbx, r10
    rbx = v4903;

    // 0x18111fc28: mov r11, r9
    r11 = v5576;

    // 0x18111fc38: mov r15, rsi
    r15 = v5024;

    // 0x18111fc3e: mov r10, qword ptr [rbp - 0x50]
    r10 = v5055;

    // 0x18111fc4c: or rdi, rdx
    rdi = v5625;

    // 0x18111fc56: mov rdx, rsi
    rdx = v5668;

    // 0x18111fc5c: imul rdx, rcx
    rdx = v5672;

    // 0x18111fc60: mov r8, rax
    r8 = v5572;

    // 0x18111fc8b: mov rax, rbx
    rax = v5602;

    // 0x18111fc9a: mov r14, r11
    r14 = v5621;

    // 0x18111fcb0: mov rdi, r10
    rdi = v5642;

    // 0x18111fcbb: or r8, rdx
    r8 = v5757;

    // 0x18111fcbe: mov r10, rsi
    r10 = v5668;

    // 0x18111fcc1: mov rdx, rsi
    rdx = v5668;

    // 0x18111fcc7: imul rdx, rcx
    rdx = v5802;

    // 0x18111fcd2: mov r9, rsi
    r9 = v5814;

    // 0x18111fd16: or r8, rdx
    r8 = v5878;

    // 0x18111fd19: mov rdx, r10
    rdx = v5798;

    // 0x18111fd1f: imul rdx, rcx
    rdx = v5919;

    // 0x18111fd23: mov r9, rsi
    r9 = v5814;

    // 0x18111fd64: or rsi, rdx
    rsi = v5982;

    // 0x18111fd67: mov rdx, r10
    rdx = v5798;

    // 0x18111fd6d: imul rdx, rcx
    rdx = v6034;

    // 0x18111fd78: mov r8, r15
    r8 = v6046;

    // 0x18111fd84: mov r13, rax
    r13 = v5734;

    // 0x18111fd8b: mov rax, qword ptr [rbp - 0xa8]
    rax = v3646;

    // 0x18111fd9a: mov rax, r14
    rax = v5753;

    // 0x18111fdad: or rsi, rdx
    rsi = v6093;

    // 0x18111fdb0: mov rdx, r10
    rdx = v5798;

    // 0x18111fdb6: imul rdx, rcx
    rdx = v6134;

    // 0x18111fdba: mov r8, r15
    r8 = v6046;

    // 0x18111fdbd: mov r11, r15
    r11 = v6046;

    // 0x18111fdd7: mov r15, qword ptr [rbp - 0x58]
    r15 = v3322;

    // 0x18111fe30: or r9, rdx
    r9 = v6255;

    // 0x18111fe3a: mov rdx, rdi
    rdx = v6313;

    // 0x18111fe40: imul rdx, rcx
    rdx = v6317;

    // 0x18111fe44: mov rcx, r11
    rcx = v6148;

    // 0x18111fe55: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3743;

    // 0x18111fe67: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3787;

    // 0x18111fe72: mov rax, qword ptr [rbp - 0x80]
    rax = v5715;

    // 0x18111fe7e: or r8, rdx
    r8 = v6363;

    // 0x18111fe81: mov rdx, r8
    rdx = v6408;

    // 0x18111fe98: add rcx, qword ptr [rbp - 0x30]
    rcx = t103;

    // 0x18111fe9c: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3830;

    // 0x18111fea6: mov r10, qword ptr [rbp - 0x38]
    r10 = v5543;

    // 0x18111feaa: imul rdx, r10
    rdx = v6447;

    // 0x18111feae: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3848;

    // 0x18111feb8: mov r9, qword ptr [rbp - 0x18]
    r9 = v3320;

    // 0x18111febc: imul rdx, r9
    rdx = v6463;

    // 0x18111fec0: mov r14, qword ptr [rbp - 0x28]
    r14 = v3355;

    // 0x18111fec4: mov rsi, r14
    rsi = v6477;

    // 0x18111feca: sub rcx, rdx
    rcx = t104;

    // 0x18111fed0: mov r8, r13
    r8 = v6074;

    // 0x18111fed7: add rdx, rsi
    rdx = v6497;

    // 0x18111feda: sub rcx, rsi
    rcx = v6489;

    // 0x18111fee7: add rsi, rcx
    rsi = t105;

    // 0x18111fef4: mov rax, qword ptr [rbp - 0x120]
    rax = v2855;

    // 0x18111fefb: lea rdi, [rax + rcx]
    rdi = t106;

    // 0x18111ff09: and rdi, rax
    rdi = t107;

    // 0x18111ff0f: mov rax, qword ptr [rbp - 0x48]
    rax = v2857;

    // 0x18111ff13: mov ecx, eax
    rcx = t108;

    // 0x18111ff15: mov r13, rax
    r13 = v6564;

    // 0x18111ff18: adc ecx, 0
    rcx = t109;

    // 0x18111ff1f: mov rsi, rcx
    rsi = v6572;

    // 0x18111ff22: shl rsi, 0x22
    rsi = t110;

    // 0x18111ff26: or rsi, rdi
    rsi = t111;

    // 0x18111ff29: sub rsi, r11
    rsi = t112;

    // 0x18111ff2c: imul rsi, r10
    rsi = v6598;

    // 0x18111ff30: add rsi, rbx
    rsi = t113;

    // 0x18111ff33: imul rsi, r9
    rsi = v6610;

    // 0x18111ff37: sub r14, rsi
    r14 = t114;

    // 0x18111ff41: add rsi, rcx
    rsi = t115;

    // 0x18111ff53: mov r11, r8
    r11 = v6505;

    // 0x18111ff56: mov rdi, rdx
    rdi = v6580;

    // 0x18111ff61: mov rax, rdx
    rax = v6580;

    // 0x18111ff85: or rdx, rcx
    rdx = v6694;

    // 0x18111ff8b: mov r14, r15
    r14 = v6180;

    // 0x18111ff94: mov r8, rax
    r8 = v6679;

    // 0x18111ff9d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4014;

    // 0x18111ffa4: sub r9, rax
    r9 = v6769;

    // 0x18111ffad: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5055;

    // 0x18111ffc3: or rbx, r9
    rbx = v6779;

    // 0x18111ffd6: mov rax, rbx
    rax = v6837;

    // 0x18111ffe0: mov r8, rax
    r8 = v6878;

    // 0x18111fff4: mov r9, rsi
    r9 = v6692;

    // 0x18111fff7: mov rsi, rax
    rsi = v6878;

    // 0x18112001f: or rdi, rcx
    rdi = v6918;

    // 0x18112002c: imul rdi, r10
    rdi = v7013;

    // 0x18112003f: mov rax, qword ptr [rbp - 0x120]
    rax = v2855;

    // 0x181120046: lea rdx, [rax + rcx]
    rdx = t116;

    // 0x18112004a: and rdx, r9
    rdx = t117;

    // 0x181120050: mov rcx, r13
    rcx = v6569;

    // 0x181120053: adc ecx, 0
    rcx = t118;

    // 0x181120056: shl rcx, 0x22
    rcx = t119;

    // 0x18112005a: or rcx, rdx
    rcx = t120;

    // 0x18112005d: mov rdx, rcx
    rdx = v7083;

    // 0x181120060: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5498;

    // 0x181120067: or rcx, qword ptr [rbp - 0x170]
    rcx = v5267;

    // 0x18112006e: mov r15, qword ptr [rbp - 0x60]
    r15 = v4995;

    // 0x181120072: or r15, qword ptr [rbp - 0x168]
    r15 = v5379;

    // 0x181120079: or r15, rcx
    r15 = v7094;

    // 0x18112008a: sub rsi, rdx
    rsi = t121;

    // 0x181120091: add rsi, rdx
    rsi = v7090;

    // 0x18112009e: mov rbx, r14
    rbx = v6735;

    // 0x1811200a4: mov rdx, rax
    rdx = v7046;

    // 0x1811200a7: sub rdx, rsi
    rdx = t122;

    // 0x1811200aa: add rdx, rcx
    rdx = t123;

    // 0x1811200b4: sub rax, rsi
    rax = t124;

    // 0x1811200bb: sub rdx, rax
    rdx = v7171;

    // 0x1811200be: mov rdi, rax
    rdi = v7189;

    // 0x1811200cb: add rax, rdx
    rax = t125;

    // 0x1811200ce: mov r13, rax
    r13 = v7205;

    // 0x1811200db: mov rax, qword ptr [rbp - 0x90]
    rax = v2918;

    // 0x1811200e2: xor rax, r8
    rax = v7215;

    // 0x1811200e9: mov rcx, rax
    rcx = v7226;

    // 0x1811200f0: mov rdx, rax
    rdx = v7226;

    // 0x1811200fa: add rdi, rsi
    rdi = v7142;

    // 0x181120119: xor r12, r9
    r12 = v7292;

    // 0x181120120: mov rcx, r12
    rcx = v7301;

    // 0x181120127: mov r8, r12
    r8 = v7301;

    // 0x181120149: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3320;

    // 0x181120151: sub rdx, r11
    rdx = v7285;

    // 0x181120163: mov r12, r14
    r12 = v6735;

    // 0x18112017f: mov r14, qword ptr [rbp - 0x158]
    r14 = v3503;

    // 0x181120186: mov r8, r14
    r8 = v7415;

    // 0x181120189: xor r8, rdi
    r8 = t126;

    // 0x18112018c: imul r8, rdi
    r8 = t127;

    // 0x181120190: mov rcx, r8
    rcx = v7426;

    // 0x181120193: shr rcx, 0x3c
    rcx = t128;

    // 0x181120197: mov rdx, r8
    rdx = v7426;

    // 0x18112019a: shr rdx, 0x20
    rdx = t129;

    // 0x18112019e: shr rdx, cl
    rdx = t130;

    // 0x1811201ab: mov rbx, r14
    rbx = v7415;

    // 0x1811201ae: mov rax, r14
    rax = v7415;

    // 0x1811201b1: xor rbx, r9
    rbx = t131;

    // 0x1811201b4: imul rbx, r9
    rbx = t132;

    // 0x1811201b8: mov rcx, rbx
    rcx = v7468;

    // 0x1811201bb: shr rcx, 0x3c
    rcx = t133;

    // 0x1811201bf: mov r14, rbx
    r14 = v7468;

    // 0x1811201c2: shr r14, 0x20
    r14 = t134;

    // 0x1811201c6: shr r14, cl
    r14 = t135;

    // 0x1811201c9: xor rdx, r8
    rdx = t136;

    // 0x1811201cc: xor r14, rbx
    r14 = t137;

    // 0x1811201cf: imul r14, r9
    r14 = t138;

    // 0x1811201d3: imul rdx, rdi
    rdx = t139;

    // 0x1811201d7: xor r14, rdx
    r14 = t140;

    // 0x1811201e4: xor r8, r14
    r8 = t141;

    // 0x1811201f1: mov rbx, rax
    rbx = v7459;

    // 0x1811201f4: xor rbx, r9
    rbx = t142;

    // 0x1811201f7: imul rbx, r9
    rbx = t143;

    // 0x1811201fb: mov rcx, rbx
    rcx = v7546;

    // 0x1811201fe: shr rcx, 0x3c
    rcx = t144;

    // 0x181120202: mov r14, rbx
    r14 = v7546;

    // 0x181120205: shr r14, 0x20
    r14 = t145;

    // 0x181120209: shr r14, cl
    r14 = t146;

    // 0x18112020c: xor r14, rbx
    r14 = t147;

    // 0x18112020f: imul r14, r9
    r14 = t148;

    // 0x181120213: xor r14, rdx
    r14 = t149;

    // 0x181120220: xor rbx, r14
    rbx = t150;

    // 0x18112022d: mov r14, rax
    r14 = v7459;

    // 0x181120230: mov rdi, rax
    rdi = v7459;

    // 0x181120233: xor r14, r9
    r14 = t151;

    // 0x181120236: imul r14, r9
    r14 = t152;

    // 0x18112023a: mov rcx, r14
    rcx = v7615;

    // 0x18112023d: shr rcx, 0x3c
    rcx = t153;

    // 0x181120241: mov r15, r14
    r15 = v7615;

    // 0x181120244: shr r15, 0x20
    r15 = t154;

    // 0x181120248: shr r15, cl
    r15 = t155;

    // 0x18112024b: or rbx, r8
    rbx = t156;

    // 0x18112024e: xor r15, r14
    r15 = t157;

    // 0x181120251: imul r15, r9
    r15 = t158;

    // 0x181120255: xor r15, rdx
    r15 = t159;

    // 0x181120262: xor rcx, r15
    rcx = t160;

    // 0x181120271: mov rax, qword ptr [rbp - 0x38]
    rax = v5543;

    // 0x18112027b: imul r10, rax
    r10 = v7405;

    // 0x18112027f: mov rsi, r12
    rsi = v7384;

    // 0x181120289: mov rax, qword ptr [rbp - 0x118]
    rax = v3369;

    // 0x18112029a: lea r8, [r11 + r10]
    r8 = v7713;

    // 0x1811202b1: or rcx, rbx
    rcx = t161;

    // 0x1811202b4: sete sil
    rsi = t162;

    // 0x1811202c2: mov r14, rdi
    r14 = v7606;

    // 0x1811202c5: xor r14, rbx
    r14 = t163;

    // 0x1811202c8: imul r14, rbx
    r14 = t164;

    // 0x1811202cc: mov rcx, r14
    rcx = v7806;

    // 0x1811202cf: shr rcx, 0x3c
    rcx = t165;

    // 0x1811202d3: mov r15, r14
    r15 = v7806;

    // 0x1811202d6: shr r15, 0x20
    r15 = t166;

    // 0x1811202da: shr r15, cl
    r15 = t167;

    // 0x1811202dd: xor r15, r14
    r15 = t168;

    // 0x1811202e0: imul r15, rbx
    r15 = t169;

    // 0x1811202e4: xor r15, rdx
    r15 = t170;

    // 0x1811202e7: sub r15, r11
    r15 = v7846;

    // 0x1811202f1: lea rcx, [r10 + r9]
    rcx = v7713;

    // 0x1811202f9: sub r15, rcx
    r15 = t171;

    // 0x181120306: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3633;

    // 0x18112030a: mov r13, rdi
    r13 = v7895;

    // 0x181120314: mov rcx, r13
    rcx = v7906;

    // 0x18112031b: mov r14, r13
    r14 = v7906;

    // 0x18112032f: add rbx, r15
    rbx = t172;

    // 0x181120343: mov r12, rdi
    r12 = v7895;

    // 0x18112034d: mov rcx, r12
    rcx = v7967;

    // 0x181120354: mov r13, r12
    r13 = v7967;

    // 0x181120365: mov rdx, rax
    rdx = v7732;

    // 0x18112039c: mov r12, rdi
    r12 = v7895;

    // 0x1811203a6: mov rcx, r12
    rcx = v8079;

    // 0x1811203ad: mov r13, r12
    r13 = v8079;

    // 0x1811203de: mov r12, rdi
    r12 = v7895;

    // 0x1811203e8: mov rcx, r12
    rcx = v8153;

    // 0x1811203ef: mov r13, r12
    r13 = v8153;

    // 0x181120437: mov rcx, rdi
    rcx = v8253;

    // 0x18112043e: mov rdx, rdi
    rdx = v8253;

    // 0x181120441: mov rax, rdi
    rax = v8253;

    // 0x181120448: shr rdx, cl
    rdx = v8270;

    // 0x18112044b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6632;

    // 0x181120452: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6651;

    // 0x181120456: mov r11, qword ptr [rbp - 0xd0]
    r11 = v7025;

    // 0x18112046b: sub rdx, qword ptr [rbp - 0x20]
    rdx = v8312;

    // 0x181120476: mov rcx, rdx
    rcx = v8319;

    // 0x18112047d: sub rcx, rbx
    rcx = v8340;

    // 0x18112049b: add r9, rbx
    r9 = v8027;

    // 0x18112049e: add r8, r9
    r8 = v7763;

    // 0x1811204a1: add r8, rdi
    r8 = v8398;

    // 0x1811204ae: mov rax, qword ptr [rbp - 0x198]
    rax = v6580;

    // 0x1811204b5: mov r12, rax
    r12 = v8416;

    // 0x1811204b8: xor r12, r15
    r12 = v8414;

    // 0x1811204bf: mov rcx, r12
    rcx = v8427;

    // 0x1811204c6: mov r14, r12
    r14 = v8427;

    // 0x1811204ee: mov r12, rax
    r12 = v8416;

    // 0x1811204f1: mov rsi, rax
    rsi = v8416;

    // 0x1811204f4: xor r12, r15
    r12 = v8477;

    // 0x1811204fb: mov rcx, r12
    rcx = v8490;

    // 0x181120502: mov r8, r12
    r8 = v8490;

    // 0x181120520: mov r12, rax
    r12 = v8416;

    // 0x181120523: xor r12, r15
    r12 = v8537;

    // 0x18112052a: mov rcx, r12
    rcx = v8548;

    // 0x181120531: mov r13, r12
    r13 = v8548;

    // 0x18112055f: mov rax, qword ptr [rbp - 0x58]
    rax = v3322;

    // 0x181120566: mov rax, qword ptr [rbp - 0x40]
    rax = v3935;

    // 0x18112058a: mov r12, rsi
    r12 = v8481;

    // 0x18112058d: xor r12, r15
    r12 = v8652;

    // 0x181120594: mov rcx, r12
    rcx = v8663;

    // 0x18112059b: mov r13, r12
    r13 = v8663;

    // 0x1811205bf: mov rax, qword ptr [rbp - 0xd8]
    rax = v7255;

    // 0x1811205c6: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7678;

    // 0x1811205e3: mov r13, rax
    r13 = v8750;

    // 0x1811205f0: mov r15, rsi
    r15 = v8481;

    // 0x1811205f3: mov r12, rsi
    r12 = v8481;

    // 0x1811205f6: xor r15, r14
    r15 = v8759;

    // 0x1811205fd: mov rcx, r15
    rcx = v8772;

    // 0x181120604: mov rax, r15
    rax = v8772;

    // 0x181120618: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7360;

    // 0x18112061c: sub rax, rsi
    rax = v8812;

    // 0x181120626: mov rcx, rax
    rcx = v8821;

    // 0x18112062d: sub rcx, rbx
    rcx = v8842;

    // 0x181120630: sub rcx, rdi
    rcx = v8850;

    // 0x181120633: sub rcx, r11
    rcx = v8858;

    // 0x181120643: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3412;

    // 0x18112064a: lea rax, [rsi + rcx]
    rax = v8884;

    // 0x181120655: add r10, r9
    r10 = v8899;

    // 0x181120658: add r10, rdi
    r10 = v8907;

    // 0x18112065b: add r10, r11
    r10 = v8915;

    // 0x18112066f: add rax, rdx
    rax = v8933;

    // 0x181120680: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3425;

    // 0x181120687: mov r9, rdi
    r9 = v8966;

    // 0x18112068a: imul r9, rax
    r9 = t173;

    // 0x181120691: imul rax, rdi
    rax = t174;

    // 0x18112069f: imul rcx, rdi
    rcx = t175;

    // 0x1811206ad: imul rdx, rdi
    rdx = t176;

    // 0x1811206bb: imul rdi, r8
    rdi = t177;

    // 0x1811206bf: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3646;

    // 0x1811206ca: add r8, r9
    r8 = v8970;

    // 0x1811206cd: add r9, rsi
    r9 = v8970;

    // 0x1811206d0: mov r10, qword ptr [rbp - 0x18]
    r10 = v3320;

    // 0x1811206d4: imul r8, r10
    r8 = v9009;

    // 0x1811206d8: add rdi, r8
    rdi = t178;

    // 0x1811206db: sub r9, r8
    r9 = t179;

    // 0x1811206de: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7695;

    // 0x1811206e2: imul r9, rsi
    r9 = v9039;

    // 0x1811206e6: add r8, r9
    r8 = t180;

    // 0x1811206e9: sub rax, r8
    rax = t181;

    // 0x1811206ec: sub rcx, r8
    rcx = t182;

    // 0x1811206ef: sub rdx, r8
    rdx = t183;

    // 0x1811206f2: add r9, rdi
    r9 = t184;

    // 0x1811206f5: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8368;

    // 0x1811206f9: or rdi, qword ptr [rbp - 0x90]
    rdi = v8009;

    // 0x181120700: mov r8, rdi
    r8 = v9095;

    // 0x181120703: mov r14, qword ptr [rbp - 0x48]
    r14 = v7734;

    // 0x181120707: or r8, r14
    r8 = v9104;

    // 0x181120715: sub rcx, rax
    rcx = v9069;

    // 0x181120718: sub rdx, rax
    rdx = v9077;

    // 0x18112071b: add r9, rax
    r9 = v9085;

    // 0x18112071e: mov r8, qword ptr [rbp - 0x70]
    r8 = v8626;

    // 0x181120726: sub rdx, rcx
    rdx = v9136;

    // 0x181120729: add r9, rcx
    r9 = v9144;

    // 0x181120730: add r9, rdx
    r9 = v9166;

    // 0x18112073a: mov rax, qword ptr [rbp - 0xa0]
    rax = v6995;

    // 0x181120741: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3438;

    // 0x181120748: sub rax, rdx
    rax = t185;

    // 0x18112074b: imul rax, rsi
    rax = v9201;

    // 0x18112074f: mov r9, rsi
    r9 = v9047;

    // 0x18112075c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3322;

    // 0x181120763: add rdx, rax
    rdx = t186;

    // 0x181120766: sub rcx, rdx
    rcx = t187;

    // 0x181120773: add r15, rcx
    r15 = t188;

    // 0x18112077a: add rax, r15
    rax = v9209;

    // 0x18112077d: add r15, rdx
    r15 = v9226;

    // 0x181120780: neg rax
    rax = t189;

    // 0x181120783: mov rcx, rax
    rcx = v9272;

    // 0x18112078a: mov rbx, rdi
    rbx = v9095;

    // 0x181120794: sub r12, r15
    r12 = t190;

    // 0x181120797: mov rdi, r15
    rdi = v9264;

    // 0x18112079a: sub r12, rcx
    r12 = v9299;

    // 0x18112079d: sub rax, rcx
    rax = v9272;

    // 0x1811207a0: add rdi, rcx
    rdi = v9307;

    // 0x1811207a7: mov r15, r8
    r15 = v9152;

    // 0x1811207aa: sub rax, r12
    rax = v9317;

    // 0x1811207ad: add rdi, r12
    rdi = v9325;

    // 0x1811207b4: add rdi, rax
    rdi = v9347;

    // 0x1811207be: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3935;

    // 0x1811207ce: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3464;

    // 0x1811207d5: mov rax, rsi
    rax = v9405;

    // 0x1811207dc: mov rdi, rcx
    rdi = v9387;

    // 0x1811207fe: mov r11, qword ptr [rbp - 0x100]
    r11 = v3477;

    // 0x18112080d: add r8, rdx
    r8 = v9435;

    // 0x181120810: add r8, rcx
    r8 = v9428;

    // 0x181120813: add rax, rsi
    rax = v9405;

    // 0x181120827: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3490;

    // 0x18112082e: mov r8, qword ptr [rbp - 0x10]
    r8 = v3743;

    // 0x181120832: sub r8, rdi
    r8 = t191;

    // 0x181120835: imul r8, r10
    r8 = v9507;

    // 0x181120843: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8731;

    // 0x181120866: lea r11, [rsi + rcx]
    r11 = v9552;

    // 0x18112086a: mov rdx, r11
    rdx = v9554;

    // 0x18112086d: sub r11, rax
    r11 = v9554;

    // 0x18112087d: mov rax, rsi
    rax = v9521;

    // 0x1811208a5: lea rcx, [r8 + rdi]
    rcx = t192;

    // 0x1811208a9: sub r11, rcx
    r11 = t193;

    // 0x1811208ac: add r11, rax
    r11 = t194;

    // 0x1811208af: imul r11, r9
    r11 = v9662;

    // 0x1811208b3: add r8, r11
    r8 = t195;

    // 0x1811208b6: neg r8
    r8 = t196;

    // 0x1811208b9: mov rax, r8
    rax = v9682;

    // 0x1811208bc: sub rax, rdi
    rax = t197;

    // 0x1811208bf: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3620;

    // 0x1811208c6: add rsi, rax
    rsi = t198;

    // 0x1811208c9: add rax, qword ptr [rbp - 0x1c0]
    rax = v9692;

    // 0x1811208da: imul rdx, rdi
    rdx = t199;

    // 0x1811208de: add r11, rcx
    r11 = t200;

    // 0x1811208e5: sub r8, rsi
    r8 = v9682;

    // 0x1811208e8: sub rax, rsi
    rax = v9710;

    // 0x1811208eb: add r11, rsi
    r11 = v9724;

    // 0x1811208ee: add rdx, r8
    rdx = t201;

    // 0x1811208f1: mov rcx, r8
    rcx = v9736;

    // 0x1811208f8: sub rax, rcx
    rax = v9744;

    // 0x1811208fb: sub rdx, rcx
    rdx = v9760;

    // 0x1811208fe: add r11, rcx
    r11 = v9752;

    // 0x181120905: sub rdx, rax
    rdx = v9782;

    // 0x181120908: add r11, rax
    r11 = v9790;

    // 0x18112090f: add r11, rdx
    r11 = v9810;

    // 0x181120912: mov r8, qword ptr [rbp - 0x30]
    r8 = v6878;

    // 0x181120916: mov r14, r8
    r14 = v9830;

    // 0x18112091c: mov rsi, r14
    rsi = v9834;

    // 0x181120929: lea rax, [r14 + r10]
    rax = v9566;

    // 0x181120934: mov r12, r8
    r12 = v9830;

    // 0x18112094a: mov rax, qword ptr [rbp - 0x98]
    rax = v6975;

    // 0x181120973: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6929;

    // 0x181120994: mov rax, qword ptr [rbp - 0x58]
    rax = v3322;

    // 0x1811209ad: mov rsi, r8
    rsi = v10047;

    // 0x1811209b0: xor rsi, r9
    rsi = v10054;

    // 0x1811209b7: mov rcx, rsi
    rcx = v10065;

    // 0x1811209be: mov rax, rsi
    rax = v10065;

    // 0x1811209dc: mov r9, r8
    r9 = v10047;

    // 0x1811209df: xor r9, rsi
    r9 = v10112;

    // 0x1811209e6: mov rcx, r9
    rcx = v10123;

    // 0x1811209ed: mov rdx, r9
    rdx = v10123;

    // 0x181120a18: mov rdi, r8
    rdi = v10047;

    // 0x181120a1b: xor rdi, rax
    rdi = v10179;

    // 0x181120a22: mov rcx, rdi
    rcx = v10190;

    // 0x181120a29: mov r9, rdi
    r9 = v10190;

    // 0x181120a54: xor r8, rdi
    r8 = v10246;

    // 0x181120a5b: mov rcx, r8
    rcx = v10255;

    // 0x181120a62: mov r9, r8
    r9 = v10255;

    // 0x181120aa1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9861;

    // 0x181120aad: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6878;

    // 0x181120abf: sub rdx, rax
    rdx = v10396;

    // 0x181120ad6: mov rsi, qword ptr [rbp - 0x108]
    rsi = v9940;

    // 0x181120ae0: mov r10, qword ptr [rbp - 0x80]
    r10 = v6929;

    // 0x181120b1a: or r15, rsi
    r15 = v10424;

    // 0x181120b3a: mov r9, r15
    r9 = v10517;

    // 0x181120b3d: xor r9, r8
    r9 = v10555;

    // 0x181120b44: mov rcx, r9
    rcx = v10566;

    // 0x181120b4b: mov rdi, r9
    rdi = v10566;

    // 0x181120b62: mov r8, r15
    r8 = v10517;

    // 0x181120b6f: xor r8, r9
    r8 = v10622;

    // 0x181120b76: mov rcx, r8
    rcx = v10631;

    // 0x181120b7d: mov r10, r8
    r10 = v10631;

    // 0x181120ba8: mov rbx, r15
    rbx = v10517;

    // 0x181120bab: xor rbx, r8
    rbx = v10687;

    // 0x181120bb2: mov rcx, rbx
    rcx = v10698;

    // 0x181120bb9: mov rdi, rbx
    rdi = v10698;

    // 0x181120bd7: mov rbx, r15
    rbx = v10517;

    // 0x181120bda: xor rbx, r8
    rbx = v10745;

    // 0x181120be1: mov rcx, rbx
    rcx = v10756;

    // 0x181120be8: mov r12, rbx
    r12 = v10756;

    // 0x181120bef: shr r12, cl
    r12 = v10771;

    // 0x181120c1c: mov r12, qword ptr [rbp - 0x200]
    r12 = v2673;

    // 0x181120c23: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8945;

    // 0x181120c2b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9178;

    // 0x181120c37: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9359;

    // 0x181120c43: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9484;

    // 0x181120c4f: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v9465;

    // 0x181120c76: mov rax, qword ptr [rbp - 0x30]
    rax = v6878;

    // 0x181120c7a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10377;

    // 0x181120c7e: add rax, rdi
    rax = v10944;

    // 0x181120c84: add rax, rdx
    rax = v10954;

    // 0x181120cd4: or rdx, rdi
    rdx = v11078;

    // 0x181120ce6: or rax, rdx
    rax = v11099;

    // 0x181120ce9: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3180;

    // 0x181120cf0: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3060;

    // 0x181120cf7: or r8, rdi
    r8 = v11149;

    // 0x181120cfa: or r8, qword ptr [rbp - 0x178]
    r8 = v3283;

    // 0x181120d01: or r8, qword ptr [rbp - 0xe8]
    r8 = v9106;

    // 0x181120d08: mov r14, qword ptr [rbp - 0x160]
    r14 = v5498;

    // 0x181120d0f: or r14, qword ptr [rbp - 0x168]
    r14 = v5379;

    // 0x181120d16: mov r9, qword ptr [rbp - 0x170]
    r9 = v5267;

    // 0x181120d1d: or r8, r9
    r8 = v11181;

    // 0x181120d20: or r8, r14
    r8 = v11174;

    // 0x181120d2a: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3503;

    // 0x181120d31: sub rsi, rax
    rsi = t202;

    // 0x181120d34: mov rdx, rsi
    rdx = v11210;

    // 0x181120d3b: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v4935;

    // 0x181120d45: add rax, rdx
    rax = v11140;

    // 0x181120d48: sub r8, rdx
    r8 = v11226;

    // 0x181120d4b: sub rsi, rdx
    rsi = v11210;

    // 0x181120d4e: mov r13, qword ptr [rbp - 0x70]
    r13 = v8626;

    // 0x181120d56: add rax, r8
    rax = v11234;

    // 0x181120d59: sub rsi, r8
    rsi = v11250;

    // 0x181120d5c: mov r8, qword ptr [rbp - 0x190]
    r8 = v8757;

    // 0x181120d67: add rsi, rax
    rsi = v11264;

    // 0x181120d72: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4995;

    // 0x181120d7c: mov rax, qword ptr [rbp - 0x48]
    rax = v7734;

    // 0x181120d80: or rax, r13
    rax = v11258;

    // 0x181120d83: mov r10, qword ptr [rbp - 0xc8]
    r10 = v9095;

    // 0x181120d8a: mov rsi, r10
    rsi = v11323;

    // 0x181120d8d: or rsi, rax
    rsi = v11316;

    // 0x181120d90: or rsi, rdx
    rsi = v11307;

    // 0x181120d93: mov rdx, qword ptr [rbp - 0x208]
    rdx = v3516;

    // 0x181120d9a: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4014;

    // 0x181120da1: sub rdx, rbx
    rdx = v11341;

    // 0x181120da4: or rsi, r8
    rsi = v11280;

    // 0x181120dab: add rsi, rbx
    rsi = v11343;

    // 0x181120db6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6995;

    // 0x181120dc5: add r15, rdx
    r15 = v11383;

    // 0x181120dd2: mov r11, qword ptr [rbp - 0x58]
    r11 = v3322;

    // 0x181120ded: or rax, rdi
    rax = v11149;

    // 0x181120df0: or rax, qword ptr [rbp - 0x1f0]
    rax = v4977;

    // 0x181120df7: or rax, r10
    rax = v11323;

    // 0x181120dfa: or rax, r9
    rax = v11181;

    // 0x181120dfd: or rax, r14
    rax = v11174;

    // 0x181120e00: mov rcx, qword ptr [rbp - 0x210]
    rcx = v3529;

    // 0x181120e07: sub rcx, r15
    rcx = t203;

    // 0x181120e0a: add r15, rsi
    r15 = v11397;

    // 0x181120e0d: sub rcx, rsi
    rcx = v11475;

    // 0x181120e10: mov rsi, rcx
    rsi = v11491;

    // 0x181120e1d: mov rdx, qword ptr [rbp - 0x218]
    rdx = v3568;

    // 0x181120e24: imul rcx, rdx
    rcx = t204;

    // 0x181120e28: mov r14, qword ptr [rbp - 0xb8]
    r14 = v6408;

    // 0x181120e2f: sub rdx, r14
    rdx = t205;

    // 0x181120e36: or rax, r8
    rax = v11280;

    // 0x181120e3d: add rsi, r15
    rsi = v11483;

    // 0x181120e48: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9530;

    // 0x181120e53: mov rdi, qword ptr [rbp - 0x220]
    rdi = v3542;

    // 0x181120e5a: mov r9, qword ptr [rbp - 0x78]
    r9 = v8731;

    // 0x181120e5e: sub rdi, r9
    rdi = v11562;

    // 0x181120e68: or rsi, r8
    rsi = v11576;

    // 0x181120e6b: mov r15, r8
    r15 = v11280;

    // 0x181120e6e: imul rsi, rdi
    rsi = v11566;

    // 0x181120e72: add rsi, r9
    rsi = v11592;

    // 0x181120e7d: mov rsi, r10
    rsi = v11323;

    // 0x181120e80: mov r9, qword ptr [rbp - 0x228]
    r9 = v3555;

    // 0x181120e99: add rdi, r9
    rdi = v11617;

    // 0x181120ea6: imul r8, r9
    r8 = t206;

    // 0x181120eb8: add r9, r8
    r9 = v11639;

    // 0x181120ebb: mov rsi, r15
    rsi = v11590;

    // 0x181120ebe: or rsi, r13
    rsi = v11258;

    // 0x181120ec5: add r9, rdi
    r9 = v11629;

    // 0x181120ed0: sub rcx, r14
    rcx = t207;

    // 0x181120ed3: sub rcx, rdx
    rcx = v11689;

    // 0x181120eda: add rcx, rdx
    rcx = v11519;

    // 0x181120edd: add rcx, r14
    rcx = v11509;

    // 0x181120ee8: mov rcx, qword ptr [rbp - 0x230]
    rcx = v3581;

    // 0x181120eef: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6837;

    // 0x181120ef3: sub rcx, rdx
    rcx = v11736;

    // 0x181120efa: add rcx, rdx
    rcx = v11738;

    // 0x181120f0f: mov rcx, qword ptr [rbp - 0x250]
    rcx = v2892;

    // 0x181120f1a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6878;

    // 0x181120f1e: sub rcx, rdx
    rcx = v11773;

    // 0x181120f29: add rcx, rdx
    rcx = v11779;

    // 0x181120f2c: mov rdx, rbx
    rdx = v11343;

    // 0x181120f2f: sub rdx, rcx
    rdx = v11801;

    // 0x181120f36: sub rax, rcx
    rax = v11775;

    // 0x181120f39: add rcx, rdx
    rcx = v11811;

    // 0x181120f3c: sub rax, rdx
    rax = v11815;

    // 0x181120f43: add rax, rcx
    rax = v11823;

    // 0x181120f4e: mov rdx, qword ptr [rbp - 0x238]
    rdx = v3607;

    // 0x181120f66: mov rsi, qword ptr [rbp - 0x240]
    rsi = v3594;

    // 0x181120f92: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v8055;

    // 0x181120fb6: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v5392;

    // 0x181120fbf: mov r9, qword ptr [rbp - 0x48]
    r9 = v7734;

    // 0x181120fc3: mov rax, r9
    rax = v11972;

    // 0x181120fc6: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8009;

    // 0x181120fcd: or rax, rdi
    rax = v11976;

    // 0x181120fd0: or rax, qword ptr [rbp - 0x40]
    rax = v9387;

    // 0x181120fd4: or r8, qword ptr [rbp - 0x60]
    r8 = v4995;

    // 0x181120fd8: or r8, rdx
    r8 = v11965;

    // 0x181120fdb: or r8, rax
    r8 = v11999;

    // 0x181120fe2: mov rax, r8
    rax = v12006;

    // 0x181120fe8: add rdx, rsi
    rdx = v12013;

    // 0x181120feb: add rax, qword ptr [rbp - 0x1d8]
    rax = v6209;

    // 0x181121020: add rcx, qword ptr [rbp - 0x120]
    rcx = t208;

    // 0x181121027: add rcx, rax
    rcx = t209;

    // 0x18112102a: mov rsi, r9
    rsi = v11972;

    // 0x18112103b: sub rax, rcx
    rax = v12103;

    // 0x181121042: add rax, rcx
    rax = v12099;

    // 0x18112104f: sub rcx, rax
    rcx = v12125;

    // 0x18112105c: add rdx, rax
    rdx = v12135;

    // 0x181121063: add rdx, rcx
    rdx = v12137;

    // 0x18112106e: mov r9, qword ptr [rbp - 0x248]
    r9 = v3451;

    // 0x181121075: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3412;

    // 0x18112109a: sub rcx, rax
    rcx = v12194;

    // 0x1811210a1: add rcx, rax
    rcx = v12190;

    // 0x1811210ae: sub rax, rcx
    rax = v12216;

    // 0x1811210bb: add rdx, rcx
    rdx = v12226;

    // 0x1811210c2: add rdx, rax
    rdx = v12228;

    // 0x1811210e5: add rcx, rax
    rcx = v12265;

    // 0x181121100: add rdx, rax
    rdx = v12281;

    // 0x181121107: add rdx, rcx
    rdx = v12283;

    // 0x18112111c: add rax, qword ptr [rbp - 0x1c8]
    rax = t210;

    // 0x181121127: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v8319;

    // 0x18112112e: sub rdx, rax
    rdx = v12328;

    // 0x181121143: add rcx, rax
    rcx = v12324;

    // 0x181121146: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8821;

    // 0x18112114d: sub rdx, rcx
    rdx = v12360;

    // 0x18112115d: add rcx, qword ptr [rbp - 0x68]
    rcx = v8886;

    // 0x181121172: add rdx, rax
    rdx = v12390;

    // 0x181121187: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7695;

    // 0x18112118b: imul rax, rcx
    rax = v12421;

    // 0x181121199: imul rdx, rcx
    rdx = v12429;

    // 0x1811211ae: sub rdx, rcx
    rdx = v12431;

    // 0x1811211c2: sub rdx, rsi
    rdx = v12449;

    // 0x1811211d6: sub rdx, rdi
    rdx = v12471;

    // 0x1811211ed: add rax, rcx
    rax = v12515;

    // 0x1811211f0: add rax, rsi
    rax = v12523;

    // 0x1811211f3: add rax, rdi
    rax = v12531;

    // 0x1811211f6: add rax, r8
    rax = v12539;

    // 0x181121211: pop rbp
    rbp = v2057;

    // 0x1803a7865: mov rsp, r12
    rsp = v10835;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10850;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10863;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9822;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11286;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11364;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11534;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11596;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11670;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v11717;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v11752;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11843;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180005711: mov rax, rcx
    rax = v12613;

    // 0x18000571e: mov rsi, rcx
    rsi = v12613;

    // 0x180005721: imul rsi, r8
    rsi = t211;

    // 0x180005725: mov r9, rsi
    r9 = v12715;

    // 0x180005728: shr r9, 0x20
    r9 = t212;

    // 0x18000572c: mov rcx, rsi
    rcx = v12715;

    // 0x18000572f: shr rcx, 0x3c
    rcx = t213;

    // 0x180005733: shr r9, cl
    r9 = t214;

    // 0x18000573f: xor rsi, r9
    rsi = t215;

    // 0x180005742: imul rsi, r8
    rsi = t216;

    // 0x180005746: xor rsi, rax
    rsi = t217;

    // 0x180005749: movabs r9, 0xfeed422b32105bbe
    r9 = 0xfeed422b32105bbe;

    // 0x180005771: imul r10, rsi
    r10 = t218;

    // 0x18000577f: xor r11, r10
    r11 = t219;

    // 0x1800057f6: imul r8, rsi
    r8 = t220;

    // 0x1800057fa: xor rax, r9
    rax = t221;

    // 0x1800057fd: xor rax, r8
    rax = t222;

    // 0x180005800: imul rcx, rsi
    rcx = t223;

    // 0x18000580b: sub r8, rcx
    r8 = t224;

    // 0x18000580e: mov rcx, rax
    rcx = v12811;

    // 0x180005815: pop rdi
    rdi = v12599;

    // 0x180005816: pop rsi
    rsi = v12641;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t225;
    *(uint8_t*)0x7fff001fee4e = t226;
    *(uint8_t*)0x7fff001fee4d = t227;
    *(uint8_t*)0x7fff001fee4c = t228;
    *(uint8_t*)0x7fff001fee4b = t229;
    *(uint8_t*)0x7fff001fee4a = t230;
    *(uint8_t*)0x7fff001fee49 = t231;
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
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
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
    *(uint8_t*)0x7fff001fee7f = t232;
    *(uint8_t*)0x7fff001fee7e = t233;
    *(uint8_t*)0x7fff001fee7d = t234;
    *(uint8_t*)0x7fff001fee7c = t235;
    *(uint8_t*)0x7fff001fee7b = t236;
    *(uint8_t*)0x7fff001fee7a = t237;
    *(uint8_t*)0x7fff001fee79 = t238;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t239;
    *(uint8_t*)0x7fff001fee26 = t240;
    *(uint8_t*)0x7fff001fee25 = t241;
    *(uint8_t*)0x7fff001fee24 = t242;
    *(uint8_t*)0x7fff001fee23 = t243;
    *(uint8_t*)0x7fff001fee22 = t244;
    *(uint8_t*)0x7fff001fee21 = t245;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t246;
    *(uint8_t*)0x7fff001feebe = t247;
    *(uint8_t*)0x7fff001feebd = t248;
    *(uint8_t*)0x7fff001feebc = t249;
    *(uint8_t*)0x7fff001feebb = t250;
    *(uint8_t*)0x7fff001feeba = t251;
    *(uint8_t*)0x7fff001feeb9 = t252;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t253;
    *(uint8_t*)0x7fff001feec6 = t254;
    *(uint8_t*)0x7fff001feec5 = t255;
    *(uint8_t*)0x7fff001feec4 = t256;
    *(uint8_t*)0x7fff001feec3 = t257;
    *(uint8_t*)0x7fff001feec2 = t258;
    *(uint8_t*)0x7fff001feec1 = t259;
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
    *(uint8_t*)0x7fff001feee7 = t260;
    *(uint8_t*)0x7fff001feee6 = t261;
    *(uint8_t*)0x7fff001feee5 = t262;
    *(uint8_t*)0x7fff001feee4 = t263;
    *(uint8_t*)0x7fff001feee3 = t264;
    *(uint8_t*)0x7fff001feee2 = t265;
    *(uint8_t*)0x7fff001feee1 = t266;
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
    *(uint8_t*)0x7fff001feeff = t267;
    *(uint8_t*)0x7fff001feefe = t268;
    *(uint8_t*)0x7fff001feefd = t269;
    *(uint8_t*)0x7fff001feefc = t270;
    *(uint8_t*)0x7fff001feefb = t271;
    *(uint8_t*)0x7fff001feefa = t272;
    *(uint8_t*)0x7fff001feef9 = t273;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t274;
    *(uint8_t*)0x7fff001fef0e = t275;
    *(uint8_t*)0x7fff001fef0d = t276;
    *(uint8_t*)0x7fff001fef0c = t277;
    *(uint8_t*)0x7fff001fef0b = t278;
    *(uint8_t*)0x7fff001fef0a = t279;
    *(uint8_t*)0x7fff001fef09 = t280;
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
    *(uint8_t*)0x7fff001fef37 = t281;
    *(uint8_t*)0x7fff001fef36 = t282;
    *(uint8_t*)0x7fff001fef35 = t283;
    *(uint8_t*)0x7fff001fef34 = t284;
    *(uint8_t*)0x7fff001fef33 = t285;
    *(uint8_t*)0x7fff001fef32 = t286;
    *(uint8_t*)0x7fff001fef31 = t287;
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
    *(uint8_t*)0x7fff001fef67 = t288;
    *(uint8_t*)0x7fff001fef66 = t289;
    *(uint8_t*)0x7fff001fef65 = t290;
    *(uint8_t*)0x7fff001fef64 = t291;
    *(uint8_t*)0x7fff001fef63 = t292;
    *(uint8_t*)0x7fff001fef62 = t293;
    *(uint8_t*)0x7fff001fef61 = t294;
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
    *(uint8_t*)0x7fff001fef7f = t295;
    *(uint8_t*)0x7fff001fef7e = t296;
    *(uint8_t*)0x7fff001fef7d = t297;
    *(uint8_t*)0x7fff001fef7c = t298;
    *(uint8_t*)0x7fff001fef7b = t299;
    *(uint8_t*)0x7fff001fef7a = t300;
    *(uint8_t*)0x7fff001fef79 = t301;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t302;
    *(uint8_t*)0x7fff001fefbe = t303;
    *(uint8_t*)0x7fff001fefbd = t304;
    *(uint8_t*)0x7fff001fefbc = t305;
    *(uint8_t*)0x7fff001fefbb = t306;
    *(uint8_t*)0x7fff001fefba = t307;
    *(uint8_t*)0x7fff001fefb9 = t308;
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

    // 0x1803acac9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fddb13: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fddb21: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180fddb33: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180fddb45: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180fddb5a: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18111f3ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t302;
    *(uint8_t*)0x7fff001fee36 = t303;
    *(uint8_t*)0x7fff001fee35 = t304;
    *(uint8_t*)0x7fff001fee34 = t305;
    *(uint8_t*)0x7fff001fee33 = t306;
    *(uint8_t*)0x7fff001fee32 = t307;
    *(uint8_t*)0x7fff001fee31 = t308;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18111f423: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t309;
    *(uint8_t*)0x7fff001fedee = t310;
    *(uint8_t*)0x7fff001feded = t311;
    *(uint8_t*)0x7fff001fedec = t312;
    *(uint8_t*)0x7fff001fedeb = t313;
    *(uint8_t*)0x7fff001fedea = t314;
    *(uint8_t*)0x7fff001fede9 = t315;
    *(uint64_t*)0x7fff001fede8 = v2857;

    // 0x18111f427: cmp rdx, rax
    *(bytes<0>*)<sym> = t316;

    // 0x18111f42a: adc edi, 0
    *(bytes<0>*)<sym> = t317;

    // 0x18111f435: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v2892;

    // 0x18111f4ba: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111f4c1: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3060;

    // 0x18111f4cb: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x18111f4de: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v2918;

    // 0x18111f507: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3032;

    // 0x18111f51a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111f521: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v3180;

    // 0x18111f52c: mov byte ptr [rbp - 6], r9b
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x18111f570: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111f577: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3283;

    // 0x18111f587: mov dword ptr [rbp - 0x12c], esi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint32_t*)0x7fff001fed04 = 0x1;

    // 0x18111f5ad: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x95e62ade65e8bf6a;

    // 0x18111f5ce: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t318;
    *(uint8_t*)0x7fff001fed16 = t319;
    *(uint8_t*)0x7fff001fed15 = t320;
    *(uint8_t*)0x7fff001fed14 = t321;
    *(uint8_t*)0x7fff001fed13 = t322;
    *(uint8_t*)0x7fff001fed12 = t323;
    *(uint8_t*)0x7fff001fed11 = t324;
    *(uint64_t*)0x7fff001fed10 = v2855;

    // 0x18111f5df: cmp rcx, rax
    *(bytes<0>*)<sym> = t325;

    // 0x18111f5ea: adc edx, 0
    *(bytes<0>*)<sym> = t326;

    // 0x18111f5f1: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0xa7;
    *(uint8_t*)0x7fff001fecae = 0xbb;
    *(uint8_t*)0x7fff001fecad = 0x9b;
    *(uint8_t*)0x7fff001fecac = 0x4e;
    *(uint8_t*)0x7fff001fecab = 0x2b;
    *(uint8_t*)0x7fff001fecaa = 0x5e;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v3412;

    // 0x18111f5fd: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t327;
    *(uint8_t*)0x7fff001fed4e = t328;
    *(uint8_t*)0x7fff001fed4d = t329;
    *(uint8_t*)0x7fff001fed4c = t330;
    *(uint8_t*)0x7fff001fed4b = t331;
    *(uint8_t*)0x7fff001fed4a = t332;
    *(uint8_t*)0x7fff001fed49 = t333;
    *(uint64_t*)0x7fff001fed48 = v3425;

    // 0x18111f609: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t334;
    *(uint8_t*)0x7fff001fed46 = t335;
    *(uint8_t*)0x7fff001fed45 = t336;
    *(uint8_t*)0x7fff001fed44 = t337;
    *(uint8_t*)0x7fff001fed43 = t338;
    *(uint8_t*)0x7fff001fed42 = t339;
    *(uint8_t*)0x7fff001fed41 = t340;
    *(uint64_t*)0x7fff001fed40 = v3438;

    // 0x18111f615: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x1;
    *(uint8_t*)0x7fff001febeb = 0x7f;
    *(uint8_t*)0x7fff001febea = 0xff;
    *(uint8_t*)0x7fff001febe9 = 0xb6;
    *(uint64_t*)0x7fff001febe8 = v3451;

    // 0x18111f621: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v3464;

    // 0x18111f62d: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v3477;

    // 0x18111f639: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t341;
    *(uint8_t*)0x7fff001fed2e = t342;
    *(uint8_t*)0x7fff001fed2d = t343;
    *(uint8_t*)0x7fff001fed2c = t344;
    *(uint8_t*)0x7fff001fed2b = t345;
    *(uint8_t*)0x7fff001fed2a = t346;
    *(uint8_t*)0x7fff001fed29 = t347;
    *(uint64_t*)0x7fff001fed28 = v3490;

    // 0x18111f648: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t348;
    *(uint8_t*)0x7fff001fecde = t349;
    *(uint8_t*)0x7fff001fecdd = t350;
    *(uint8_t*)0x7fff001fecdc = t351;
    *(uint8_t*)0x7fff001fecdb = t352;
    *(uint8_t*)0x7fff001fecda = t353;
    *(uint8_t*)0x7fff001fecd9 = t354;
    *(uint64_t*)0x7fff001fecd8 = v3503;

    // 0x18111f657: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = t355;
    *(uint8_t*)0x7fff001fec2e = t356;
    *(uint8_t*)0x7fff001fec2d = t357;
    *(uint8_t*)0x7fff001fec2c = t358;
    *(uint8_t*)0x7fff001fec2b = t359;
    *(uint8_t*)0x7fff001fec2a = t360;
    *(uint8_t*)0x7fff001fec29 = t361;
    *(uint64_t*)0x7fff001fec28 = v3516;

    // 0x18111f666: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec27 = t362;
    *(uint8_t*)0x7fff001fec26 = t363;
    *(uint8_t*)0x7fff001fec25 = t364;
    *(uint8_t*)0x7fff001fec24 = t365;
    *(uint8_t*)0x7fff001fec23 = t366;
    *(uint8_t*)0x7fff001fec22 = t367;
    *(uint8_t*)0x7fff001fec21 = t368;
    *(uint64_t*)0x7fff001fec20 = v3529;

    // 0x18111f675: mov qword ptr [rbp - 0x220], rdi
    *(uint8_t*)0x7fff001fec17 = t369;
    *(uint8_t*)0x7fff001fec16 = t370;
    *(uint8_t*)0x7fff001fec15 = t371;
    *(uint8_t*)0x7fff001fec14 = t372;
    *(uint8_t*)0x7fff001fec13 = t373;
    *(uint8_t*)0x7fff001fec12 = t374;
    *(uint8_t*)0x7fff001fec11 = t375;
    *(uint64_t*)0x7fff001fec10 = v3542;

    // 0x18111f684: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fec0f = t376;
    *(uint8_t*)0x7fff001fec0e = t377;
    *(uint8_t*)0x7fff001fec0d = t378;
    *(uint8_t*)0x7fff001fec0c = t379;
    *(uint8_t*)0x7fff001fec0b = t380;
    *(uint8_t*)0x7fff001fec0a = t381;
    *(uint8_t*)0x7fff001fec09 = t382;
    *(uint64_t*)0x7fff001fec08 = v3555;

    // 0x18111f693: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = t383;
    *(uint8_t*)0x7fff001fec1e = t384;
    *(uint8_t*)0x7fff001fec1d = t385;
    *(uint8_t*)0x7fff001fec1c = t386;
    *(uint8_t*)0x7fff001fec1b = t387;
    *(uint8_t*)0x7fff001fec1a = t388;
    *(uint8_t*)0x7fff001fec19 = t389;
    *(uint64_t*)0x7fff001fec18 = v3568;

    // 0x18111f6a2: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = t390;
    *(uint8_t*)0x7fff001fec06 = t391;
    *(uint8_t*)0x7fff001fec05 = t392;
    *(uint8_t*)0x7fff001fec04 = t393;
    *(uint8_t*)0x7fff001fec03 = t394;
    *(uint8_t*)0x7fff001fec02 = t395;
    *(uint8_t*)0x7fff001fec01 = t396;
    *(uint64_t*)0x7fff001fec00 = v3581;

    // 0x18111f6b1: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v3594;

    // 0x18111f6c0: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v3607;

    // 0x18111f6cf: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v3620;

    // 0x18111f6de: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3633;

    // 0x18111f6e5: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3646;

    // 0x18111f6f6: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3320;

    // 0x18111f701: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3355;

    // 0x18111f712: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3369;

    // 0x18111f71d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3743;

    // 0x18111f727: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3758;

    // 0x18111f73c: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3787;

    // 0x18111f743: cmp rax, rsi
    *(bytes<0>*)<sym> = v3778;

    // 0x18111f752: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3830;

    // 0x18111f75c: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3848;

    // 0x18111f77f: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x25;
    *(uint8_t*)0x7fff001fedde = 0x7a;
    *(uint8_t*)0x7fff001feddd = 0x74;
    *(uint8_t*)0x7fff001feddc = 0x9c;
    *(uint8_t*)0x7fff001feddb = 0x85;
    *(uint8_t*)0x7fff001fedda = 0xa1;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v3322;

    // 0x18111f783: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x575b843fe2e8f0e5;

    // 0x18111f786: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x18111f796: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x575b843fe2e8f0e6;

    // 0x18111f79d: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3935;

    // 0x18111f7b1: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t397;
    *(uint8_t*)0x7fff001fee06 = t398;
    *(uint8_t*)0x7fff001fee05 = t399;
    *(uint8_t*)0x7fff001fee04 = t400;
    *(uint8_t*)0x7fff001fee03 = t401;
    *(uint8_t*)0x7fff001fee02 = t402;
    *(uint8_t*)0x7fff001fee01 = t403;
    *(uint64_t*)0x7fff001fee00 = v3957;

    // 0x18111f7d9: mov qword ptr [rbp - 0x200], r12
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x7f;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x1f;
    *(uint8_t*)0x7fff001fec31 = 0xee;
    *(uint64_t*)0x7fff001fec30 = v2673;

    // 0x18111f7fa: mov eax, r8d
    *(bytes<0>*)<sym> = t404;

    // 0x18111f7fd: and eax, r14d
    *(bytes<0>*)<sym> = t405;

    // 0x18111f800: shl eax, 2
    *(bytes<0>*)<sym> = t406;

    // 0x18111f809: mov ecx, r8d
    *(bytes<0>*)<sym> = t404;

    // 0x18111f80c: and ecx, r9d
    *(bytes<0>*)<sym> = t407;

    // 0x18111f80f: lea ecx, [rax + rcx*4]
    *(bytes<0>*)<sym> = t408;

    // 0x18111f819: mov ebx, r10d
    *(bytes<0>*)<sym> = t409;

    // 0x18111f81c: and ebx, r14d
    *(bytes<0>*)<sym> = t410;

    // 0x18111f81f: shl ebx, 2
    *(bytes<0>*)<sym> = t411;

    // 0x18111f822: mov esi, r8d
    *(bytes<0>*)<sym> = t404;

    // 0x18111f825: shr esi, 0x12
    *(bytes<0>*)<sym> = t412;

    // 0x18111f828: and esi, 3
    *(bytes<0>*)<sym> = t413;

    // 0x18111f82b: mov edi, r10d
    *(bytes<0>*)<sym> = t409;

    // 0x18111f82e: and edi, r9d
    *(bytes<0>*)<sym> = t414;

    // 0x18111f831: lea r13d, [rbx + rdi*4]
    *(bytes<0>*)<sym> = t415;

    // 0x18111f835: or esi, r13d
    *(bytes<0>*)<sym> = t416;

    // 0x18111f838: cmp ecx, eax
    *(bytes<0>*)<sym> = t417;

    // 0x18111f83a: adc esi, 0
    *(bytes<0>*)<sym> = t418;

    // 0x18111f83f: shl esi, 0x14
    *(bytes<0>*)<sym> = t419;

    // 0x18111f842: or esi, ecx
    *(bytes<0>*)<sym> = t420;

    // 0x18111f84a: and edi, r15d
    *(bytes<0>*)<sym> = t421;

    // 0x18111f850: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4014;

    // 0x18111f859: and esi, r11d
    *(bytes<0>*)<sym> = t422;

    // 0x18111f865: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18111f86b: cmp r12d, esi
    *(bytes<0>*)<sym> = t423;

    // 0x18111f874: shr edx, 1
    *(bytes<0>*)<sym> = t424;

    // 0x18111f87d: and r14d, r12d
    *(bytes<0>*)<sym> = t425;

    // 0x18111f880: shl r14d, 2
    *(bytes<0>*)<sym> = t426;

    // 0x18111f884: shr r10d, 0x12
    *(bytes<0>*)<sym> = t427;

    // 0x18111f888: and r10d, 3
    *(bytes<0>*)<sym> = t428;

    // 0x18111f88c: and r9d, r12d
    *(bytes<0>*)<sym> = t429;

    // 0x18111f891: cmp ebx, r13d
    *(bytes<0>*)<sym> = t430;

    // 0x18111f897: lea ebx, [r14 + r9*4]
    *(bytes<0>*)<sym> = t431;

    // 0x18111f89b: or r10d, ebx
    *(bytes<0>*)<sym> = t432;

    // 0x18111f89e: cmp edi, r13d
    *(bytes<0>*)<sym> = t433;

    // 0x18111f8a1: adc r10d, eax
    *(bytes<0>*)<sym> = t434;

    // 0x18111f8a4: and r15d, r10d
    *(bytes<0>*)<sym> = t435;

    // 0x18111f8a7: shl r10d, 0x13
    *(bytes<0>*)<sym> = t436;

    // 0x18111f8ab: or r10d, edx
    *(bytes<0>*)<sym> = t437;

    // 0x18111f8b1: add ecx, r11d
    *(bytes<0>*)<sym> = t438;

    // 0x18111f8c2: and edx, ecx
    *(bytes<0>*)<sym> = t439;

    // 0x18111f8d3: mov dword ptr [rbp - 0x38], edi
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x18111f8de: cmp dword ptr [rbp - 0x50], edx
    *(bytes<0>*)<sym> = t440;

    // 0x18111f8e5: mov dword ptr [rbp - 0x60], r11d
    *(uint32_t*)0x7fff001fedd0 = t441;

    // 0x18111f8e9: add r10d, r11d
    *(bytes<0>*)<sym> = t438;

    // 0x18111f8ee: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = t442;

    // 0x18111f8f8: mov r10d, edx
    *(bytes<0>*)<sym> = t443;

    // 0x18111f8fb: and r10d, r11d
    *(bytes<0>*)<sym> = t444;

    // 0x18111f8fe: or r10d, edi
    *(bytes<0>*)<sym> = t445;

    // 0x18111f904: shr r9d, 2
    *(bytes<0>*)<sym> = t446;

    // 0x18111f908: shr r12d, 0x12
    *(bytes<0>*)<sym> = t447;

    // 0x18111f90c: and r12d, 3
    *(bytes<0>*)<sym> = t448;

    // 0x18111f916: cmp r14d, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x18111f91c: cmp r15d, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x18111f91f: lea ebx, [r12 + r8*4]
    *(bytes<0>*)<sym> = t451;

    // 0x18111f923: adc ecx, ebx
    *(bytes<0>*)<sym> = t452;

    // 0x18111f927: shl ebx, 0x12
    *(bytes<0>*)<sym> = t453;

    // 0x18111f92a: or ebx, r9d
    *(bytes<0>*)<sym> = t454;

    // 0x18111f93c: add eax, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x18111f93f: and r13d, eax
    *(bytes<0>*)<sym> = t456;

    // 0x18111f95c: cmp dword ptr [rbp - 0x38], r13d
    *(bytes<0>*)<sym> = t457;

    // 0x18111f969: add ebx, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x18111f96c: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t458;

    // 0x18111f97c: movzx eax, dl
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x18111f9b2: cmp rax, 0x50
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111fa1a: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4935;

    // 0x18111fa29: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4952;

    // 0x18111fa44: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v4977;

    // 0x18111fa55: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4995;

    // 0x18111fa78: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v5055;

    // 0x18111fa83: cmp rcx, rax
    *(bytes<0>*)<sym> = v5080;

    // 0x18111fa8a: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18111fb04: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111fb0b: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5267;

    // 0x18111fb16: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18111fb49: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5239;

    // 0x18111fb5c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111fb63: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5379;

    // 0x18111fb70: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v5392;

    // 0x18111fbbc: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111fbc3: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5498;

    // 0x18111fbd1: mov dword ptr [rbp - 0x128], r8d
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x1;
    *(uint32_t*)0x7fff001fed08 = 0x1;

    // 0x18111fbf8: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5543;

    // 0x18111fc20: mov qword ptr [rdx + rdi], r8
    *(uint64_t*)0x7fff001fecf0 = v5533;

    // 0x18111fc3b: cmp rdx, rsi
    *(bytes<0>*)<sym> = v5625;

    // 0x18111fc87: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5715;

    // 0x18111fc92: mov qword ptr [r8 + r9], rdi
    *(uint64_t*)0x7fff001fecf0 = v5715;

    // 0x18111fcaa: cmp rdx, r15
    *(bytes<0>*)<sym> = v5757;

    // 0x18111fcfc: mov qword ptr [r9 + r8], r11
    *(uint64_t*)0x7fff001fecf0 = v5853;

    // 0x18111fd07: cmp rdx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111fd54: cmp rdx, r15
    *(bytes<0>*)<sym> = v5982;

    // 0x18111fd5c: mov qword ptr [r9 + r8], r11
    *(uint64_t*)0x7fff001fecf0 = v5968;

    // 0x18111fd92: mov dword ptr [r8 + rsi], eax
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x18111fda0: cmp rdx, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111fdde: mov qword ptr [rbp - 0x1d0], r14
    *(uint8_t*)0x7fff001fec67 = 0x8a;
    *(uint8_t*)0x7fff001fec66 = 0x8c;
    *(uint8_t*)0x7fff001fec65 = 0x82;
    *(uint8_t*)0x7fff001fec64 = 0x7;
    *(uint8_t*)0x7fff001fec63 = 0xcc;
    *(uint8_t*)0x7fff001fec62 = 0x47;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v6182;

    // 0x18111fdf4: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v6209;

    // 0x18111fdff: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v6228;

    // 0x18111fe1b: cmp rdx, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111fe26: movdqu xmmword ptr [r8 + rsi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x18111fe60: cmp rdx, qword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = v6363;

    // 0x18111fe76: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6388;

    // 0x18111fe84: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6408;

    // 0x18111ff0c: cmp rdi, rcx
    *(bytes<0>*)<sym> = t461;

    // 0x18111ff13: mov ecx, eax
    *(bytes<0>*)<sym> = t462;

    // 0x18111ff18: adc ecx, 0
    *(bytes<0>*)<sym> = t463;

    // 0x18111ff44: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t464;
    *(uint8_t*)0x7fff001fed56 = t465;
    *(uint8_t*)0x7fff001fed55 = t466;
    *(uint8_t*)0x7fff001fed54 = t467;
    *(uint8_t*)0x7fff001fed53 = t468;
    *(uint8_t*)0x7fff001fed52 = t469;
    *(uint8_t*)0x7fff001fed51 = t470;
    *(uint64_t*)0x7fff001fed50 = v6632;

    // 0x18111ff4f: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v6651;

    // 0x18111ff64: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6580;

    // 0x18111ff78: cmp rcx, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111ffaa: cmp r9, r8
    *(bytes<0>*)<sym> = v6779;

    // 0x18111ffb4: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18111ffc6: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6837;

    // 0x18111ffd0: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18111ffdc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6878;

    // 0x18111ffe6: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v6898;

    // 0x18111fffe: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6929;

    // 0x181120004: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18112000a: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v6962;

    // 0x181120014: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6975;

    // 0x181120022: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6995;

    // 0x181120033: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v7025;

    // 0x18112004d: cmp rdx, rcx
    *(bytes<0>*)<sym> = t471;

    // 0x181120053: adc ecx, 0
    *(bytes<0>*)<sym> = t472;

    // 0x18112007c: mov qword ptr [rbp - 0x1b8], r15
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v7110;

    // 0x1811200fd: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t473;
    *(uint8_t*)0x7fff001fed5e = t474;
    *(uint8_t*)0x7fff001fed5d = t475;
    *(uint8_t*)0x7fff001fed5c = t476;
    *(uint8_t*)0x7fff001fed5b = t477;
    *(uint8_t*)0x7fff001fed5a = t478;
    *(uint8_t*)0x7fff001fed59 = t479;
    *(uint64_t*)0x7fff001fed58 = v7255;

    // 0x18112026a: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v7678;

    // 0x181120277: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7695;

    // 0x181120286: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xa;

    // 0x181120292: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7734;

    // 0x181120296: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v7360;

    // 0x1811202ea: mov qword ptr [rbp - 0x1c8], r15
    *(uint8_t*)0x7fff001fec6f = t480;
    *(uint8_t*)0x7fff001fec6e = t481;
    *(uint8_t*)0x7fff001fec6d = t482;
    *(uint8_t*)0x7fff001fec6c = t483;
    *(uint8_t*)0x7fff001fec6b = t484;
    *(uint8_t*)0x7fff001fec6a = t485;
    *(uint8_t*)0x7fff001fec69 = t486;
    *(uint64_t*)0x7fff001fec68 = v7853;

    // 0x1811202f5: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7872;

    // 0x18112036a: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8009;

    // 0x181120384: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf200188986ae2cac;

    // 0x18112038b: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8055;

    // 0x1811203cb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4d8d41f96778dcdb;

    // 0x1811203d1: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181120418: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x678bc5f6e6605817;

    // 0x181120420: mov dword ptr [rbp - 0x124], eax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x18112045d: mov qword ptr [rdi + rcx], r11
    *(uint8_t*)0x2f7 = 0x0;
    *(uint8_t*)0x2f6 = 0x0;
    *(uint8_t*)0x2f5 = 0x0;
    *(uint8_t*)0x2f4 = 0x0;
    *(uint8_t*)0x2f3 = 0x0;
    *(uint8_t*)0x2f2 = 0x0;
    *(uint8_t*)0x2f1 = 0x0;
    *(uint64_t*)0x2f0 = v8288;

    // 0x18112046f: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x60;
    *(uint8_t*)0x7fff001fed56 = 0x1b;
    *(uint8_t*)0x7fff001fed55 = 0x75;
    *(uint8_t*)0x7fff001fed54 = 0xf3;
    *(uint8_t*)0x7fff001fed53 = 0x87;
    *(uint8_t*)0x7fff001fed52 = 0xd0;
    *(uint8_t*)0x7fff001fed51 = 0xe5;
    *(uint64_t*)0x7fff001fed50 = v8319;

    // 0x181120493: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8368;

    // 0x181120571: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8626;

    // 0x1811205bc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x889dce9456add94f;

    // 0x1811205d1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8731;

    // 0x18112061f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xc1;
    *(uint8_t*)0x7fff001fed5e = 0xe9;
    *(uint8_t*)0x7fff001fed5d = 0x88;
    *(uint8_t*)0x7fff001fed5c = 0x16;
    *(uint8_t*)0x7fff001fed5b = 0xb9;
    *(uint8_t*)0x7fff001fed5a = 0xce;
    *(uint8_t*)0x7fff001fed59 = 0xc1;
    *(uint64_t*)0x7fff001fed58 = v8821;

    // 0x18112064e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xa7;
    *(uint8_t*)0x7fff001fedce = 0xbb;
    *(uint8_t*)0x7fff001fedcd = 0x9b;
    *(uint8_t*)0x7fff001fedcc = 0x4e;
    *(uint8_t*)0x7fff001fedcb = 0x2b;
    *(uint8_t*)0x7fff001fedca = 0x5e;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v8886;

    // 0x181120672: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xf4;
    *(uint8_t*)0x7fff001fee16 = 0xb7;
    *(uint8_t*)0x7fff001fee15 = 0x23;
    *(uint8_t*)0x7fff001fee14 = 0xab;
    *(uint8_t*)0x7fff001fee13 = 0x9d;
    *(uint8_t*)0x7fff001fee12 = 0x47;
    *(uint8_t*)0x7fff001fee11 = 0x5d;
    *(uint64_t*)0x7fff001fee10 = v8945;

    // 0x18112070a: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9106;

    // 0x181120733: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t487;
    *(uint8_t*)0x7fff001fed66 = t488;
    *(uint8_t*)0x7fff001fed65 = t489;
    *(uint8_t*)0x7fff001fed64 = t490;
    *(uint8_t*)0x7fff001fed63 = t491;
    *(uint8_t*)0x7fff001fed62 = t492;
    *(uint8_t*)0x7fff001fed61 = t493;
    *(uint64_t*)0x7fff001fed60 = v9178;

    // 0x18112078d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9095;

    // 0x1811207b7: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t494;
    *(uint8_t*)0x7fff001fed46 = t495;
    *(uint8_t*)0x7fff001fed45 = t496;
    *(uint8_t*)0x7fff001fed44 = t497;
    *(uint8_t*)0x7fff001fed43 = t498;
    *(uint8_t*)0x7fff001fed42 = t499;
    *(uint8_t*)0x7fff001fed41 = t500;
    *(uint64_t*)0x7fff001fed40 = v9359;

    // 0x1811207c7: mov qword ptr [rbp - 0x190], r13
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v8757;

    // 0x1811207df: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9387;

    // 0x181120816: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9465;

    // 0x181120820: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9484;

    // 0x18112084e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9530;

    // 0x18112088e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181120897: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x181120922: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9843;

    // 0x18112092d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9861;

    // 0x18112093b: cmp rax, rsi
    *(bytes<0>*)<sym> = v9874;

    // 0x18112095e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9940;

    // 0x181120965: cmp rcx, qword ptr [rbp - 0x1a0]
    *(bytes<0>*)<sym> = v9940;

    // 0x181120988: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x181120a9d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10362;

    // 0x181120aa9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10377;

    // 0x181120add: cmp rax, rsi
    *(bytes<0>*)<sym> = v10417;

    // 0x181120b04: cmp qword ptr [rbp - 0x110], 0
    *(bytes<0>*)<sym> = v9843;

    // 0x181120c27: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xf4;
    *(uint8_t*)0x7fff001fee46 = 0xb7;
    *(uint8_t*)0x7fff001fee45 = 0x23;
    *(uint8_t*)0x7fff001fee44 = 0xab;
    *(uint8_t*)0x7fff001fee43 = 0x9d;
    *(uint8_t*)0x7fff001fee42 = 0x47;
    *(uint8_t*)0x7fff001fee41 = 0x5d;
    *(uint64_t*)0x7fff001fee40 = v10837;

    // 0x181120c32: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t501;
    *(uint8_t*)0x7fff001fee4e = t502;
    *(uint8_t*)0x7fff001fee4d = t503;
    *(uint8_t*)0x7fff001fee4c = t504;
    *(uint8_t*)0x7fff001fee4b = t505;
    *(uint8_t*)0x7fff001fee4a = t506;
    *(uint8_t*)0x7fff001fee49 = t507;
    *(uint64_t*)0x7fff001fee48 = v10850;

    // 0x181120c3e: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t508;
    *(uint8_t*)0x7fff001fee7e = t509;
    *(uint8_t*)0x7fff001fee7d = t510;
    *(uint8_t*)0x7fff001fee7c = t511;
    *(uint8_t*)0x7fff001fee7b = t512;
    *(uint8_t*)0x7fff001fee7a = t513;
    *(uint8_t*)0x7fff001fee79 = t514;
    *(uint64_t*)0x7fff001fee78 = v10863;

    // 0x181120c4a: mov qword ptr [r12 + 0x70], rcx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v10876;

    // 0x181120c56: mov qword ptr [r12 + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v10889;

    // 0x181120cd7: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181120cdd: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t515;
    *(uint8_t*)0x7fff001feebe = t516;
    *(uint8_t*)0x7fff001feebd = t517;
    *(uint8_t*)0x7fff001feebc = t518;
    *(uint8_t*)0x7fff001feebb = t519;
    *(uint8_t*)0x7fff001feeba = t520;
    *(uint8_t*)0x7fff001feeb9 = t521;
    *(uint64_t*)0x7fff001feeb8 = v9822;

    // 0x181120d23: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v11190;

    // 0x181120d6a: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v11286;

    // 0x181120dae: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v11364;

    // 0x181120e40: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v11534;

    // 0x181120e75: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t522;
    *(uint8_t*)0x7fff001fef0e = t523;
    *(uint8_t*)0x7fff001fef0d = t524;
    *(uint8_t*)0x7fff001fef0c = t525;
    *(uint8_t*)0x7fff001fef0b = t526;
    *(uint8_t*)0x7fff001fef0a = t527;
    *(uint8_t*)0x7fff001fef09 = t528;
    *(uint64_t*)0x7fff001fef08 = v11596;

    // 0x181120ec8: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t529;
    *(uint8_t*)0x7fff001fef36 = t530;
    *(uint8_t*)0x7fff001fef35 = t531;
    *(uint8_t*)0x7fff001fef34 = t532;
    *(uint8_t*)0x7fff001fef33 = t533;
    *(uint8_t*)0x7fff001fef32 = t534;
    *(uint8_t*)0x7fff001fef31 = t535;
    *(uint64_t*)0x7fff001fef30 = v11670;

    // 0x181120ee0: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v11717;

    // 0x181120efd: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v11752;

    // 0x181120f46: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11843;

    // 0x181120ff9: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v12040;

    // 0x181121001: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v12032;

    // 0x181121066: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xce;
    *(uint8_t*)0x7fff001fefde = 0x4c;
    *(uint8_t*)0x7fff001fefdd = 0xef;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0xac;
    *(uint8_t*)0x7fff001fefda = 0x2e;
    *(uint8_t*)0x7fff001fefd9 = 0x86;
    *(uint64_t*)0x7fff001fefd8 = v12149;

    // 0x1811210c5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x1d;
    *(uint8_t*)0x7fff001fefe6 = 0x65;
    *(uint8_t*)0x7fff001fefe5 = 0x4e;
    *(uint8_t*)0x7fff001fefe4 = 0x20;
    *(uint8_t*)0x7fff001fefe3 = 0x7f;
    *(uint8_t*)0x7fff001fefe2 = 0xb5;
    *(uint8_t*)0x7fff001fefe1 = 0x8e;
    *(uint64_t*)0x7fff001fefe0 = v12240;

    // 0x18112110a: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v12295;

    // 0x181121175: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v12402;

    // 0x1803a7868: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x78;
    *(uint64_t*)0x7fff001fee38 = 0x1803a786d;

    // 0x1803a7875: call 0x18000570b
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x78;
    *(uint64_t*)0x7fff001feff8 = 0x1803a787a;

    // 0x18000570b: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v12641;

    // 0x18000570c: push rdi
    *(uint8_t*)0x7fff001fefef = t536;
    *(uint8_t*)0x7fff001fefee = t537;
    *(uint8_t*)0x7fff001fefed = t538;
    *(uint8_t*)0x7fff001fefec = t539;
    *(uint8_t*)0x7fff001fefeb = t540;
    *(uint8_t*)0x7fff001fefea = t541;
    *(uint8_t*)0x7fff001fefe9 = t542;
    *(uint64_t*)0x7fff001fefe8 = v12599;

    // 0x180005736: test rdx, rdx
    *(bytes<0>*)<sym> = v12615;

    // 0x180005782: cmp rdx, r11
    *(bytes<0>*)<sym> = t543;

    // 0x6f5396d1d2df0582: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t544;
    *(uint8_t*)0x54fad79fb6204fed = t544;

    // 0x6f5396d1d2df0584: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t545;
    *(uint8_t*)0x54fad79fb6204fed = t545;

    // 0x6f5396d1d2df0586: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t546;
    *(uint8_t*)0x54fad79fb6204fed = t546;

    // 0x6f5396d1d2df0588: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t547;
    *(uint8_t*)0x54fad79fb6204fed = t547;

    // 0x6f5396d1d2df058a: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t548;
    *(uint8_t*)0x54fad79fb6204fed = t548;

    // 0x6f5396d1d2df058c: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t549;
    *(uint8_t*)0x54fad79fb6204fed = t549;

    // 0x6f5396d1d2df058e: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t550;
    *(uint8_t*)0x54fad79fb6204fed = t550;

    // 0x6f5396d1d2df0590: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t551;
    *(uint8_t*)0x54fad79fb6204fed = t551;

    // 0x6f5396d1d2df0592: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t552;
    *(uint8_t*)0x54fad79fb6204fed = t552;

    // 0x6f5396d1d2df0594: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t553;
    *(uint8_t*)0x54fad79fb6204fed = t553;

    // 0x6f5396d1d2df0596: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t554;
    *(uint8_t*)0x54fad79fb6204fed = t554;

    // 0x6f5396d1d2df0598: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t555;
    *(uint8_t*)0x54fad79fb6204fed = t555;

    // 0x6f5396d1d2df059a: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t556;
    *(uint8_t*)0x54fad79fb6204fed = t556;

    // 0x6f5396d1d2df059c: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t557;
    *(uint8_t*)0x54fad79fb6204fed = t557;

    // 0x6f5396d1d2df059e: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t558;
    *(uint8_t*)0x54fad79fb6204fed = t558;

    // 0x6f5396d1d2df05a0: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t559;
    *(uint8_t*)0x54fad79fb6204fed = t559;

    // 0x6f5396d1d2df05a2: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t560;
    *(uint8_t*)0x54fad79fb6204fed = t560;

    // 0x6f5396d1d2df05a4: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t561;
    *(uint8_t*)0x54fad79fb6204fed = t561;

    // 0x6f5396d1d2df05a6: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t562;
    *(uint8_t*)0x54fad79fb6204fed = t562;

    // 0x6f5396d1d2df05a8: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t563;
    *(uint8_t*)0x54fad79fb6204fed = t563;

    // 0x6f5396d1d2df05aa: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t564;
    *(uint8_t*)0x54fad79fb6204fed = t564;

    // 0x6f5396d1d2df05ac: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t565;
    *(uint8_t*)0x54fad79fb6204fed = t565;

    // 0x6f5396d1d2df05ae: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t566;
    *(uint8_t*)0x54fad79fb6204fed = t566;

    // 0x6f5396d1d2df05b0: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t567;
    *(uint8_t*)0x54fad79fb6204fed = t567;

    // 0x6f5396d1d2df05b2: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t568;
    *(uint8_t*)0x54fad79fb6204fed = t568;

    // 0x6f5396d1d2df05b4: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t569;
    *(uint8_t*)0x54fad79fb6204fed = t569;

    // 0x6f5396d1d2df05b6: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t570;
    *(uint8_t*)0x54fad79fb6204fed = t570;

    // 0x6f5396d1d2df05b8: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t571;
    *(uint8_t*)0x54fad79fb6204fed = t571;

    // 0x6f5396d1d2df05ba: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t572;
    *(uint8_t*)0x54fad79fb6204fed = t572;

    // 0x6f5396d1d2df05bc: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t573;
    *(uint8_t*)0x54fad79fb6204fed = t573;

    // 0x6f5396d1d2df05be: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t574;
    *(uint8_t*)0x54fad79fb6204fed = t574;

    // 0x6f5396d1d2df05c0: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t575;
    *(uint8_t*)0x54fad79fb6204fed = t575;

    // 0x6f5396d1d2df05c2: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t576;
    *(uint8_t*)0x54fad79fb6204fed = t576;

    // 0x6f5396d1d2df05c4: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t577;
    *(uint8_t*)0x54fad79fb6204fed = t577;

    // 0x6f5396d1d2df05c6: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t578;
    *(uint8_t*)0x54fad79fb6204fed = t578;

    // 0x6f5396d1d2df05c8: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t579;
    *(uint8_t*)0x54fad79fb6204fed = t579;

    // 0x6f5396d1d2df05ca: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t580;
    *(uint8_t*)0x54fad79fb6204fed = t580;

    // 0x6f5396d1d2df05cc: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t581;
    *(uint8_t*)0x54fad79fb6204fed = t581;

    // 0x6f5396d1d2df05ce: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t582;
    *(uint8_t*)0x54fad79fb6204fed = t582;

    // 0x6f5396d1d2df05d0: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t583;
    *(uint8_t*)0x54fad79fb6204fed = t583;

    // 0x6f5396d1d2df05d2: add byte ptr [rax], al
    *(uint8_t*)0x54fad79fb6204fed = t584;
    *(uint8_t*)0x54fad79fb6204fed = t584;
```
