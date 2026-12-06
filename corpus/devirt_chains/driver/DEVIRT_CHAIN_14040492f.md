# Devirtualized pseudocode — chain driver_14040492f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040492f` |
| seed | `0xa49b973e679474bd` |
| insns_emulated | `1200` |
| expected_insns | `1036` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1075 |
| raw mem_writes | 1291 |
| stmts after lifting | 2366 |
| constant-only writes before fold | 1352 |
| constant-only writes after fold  | 1352 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 779 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3464 * v3472)
    t2 = zext<?>(v3491)
    t3 = zext<?>(v3494)
    t4 = zext<?>(v3504)
    t5 = zext<?>(v3507)
    t6 = (v3515 >> 0x1d)
    t7 = (v3535 >> 0x1d)
    t8 = zext<?>(v3544)
    t9 = zext<?>(v3547)
   t10 = concat(0x0, (((~(v3564) & ~(v3568)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3572)
   t12 = zext<?>(v3581)
   t13 = (v3582 << 0x1d)
   t14 = (v3508 | v3592)
   t15 = (v3502 >> 0x3a)
   t16 = (v3485 >> 0x3a)
   t17 = concat(extract<63:8>(v3613), (extract<7:0>(v3613) + extract<7:0>(v3606)))
   t18 = zext<?>(v3628)
   t19 = concat(extract<63:8>(v3548), (((~(v3638) & ~(v3642)) == 1) ? 0x1 : 0x0))
   t20 = concat(0xc822f58f88f392, ((v3768 == 1) ? 0x1 : 0x0))
   t21 = concat(0x0, ((((~(v3564) & ~(v3568)) == 1) ? 0x1 : 0x0) & ((v3768 == 1) ? 0x1 : 0x0)))
   t22 = concat(0x0, (((((~(v3564) & ~(v3568)) == 1) ? 0x1 : 0x0) & ((v3768 == 1) ? 0x1 : 0x0)) | (((~(v3638) & ~(v3642)) == 1) ? 0x1 : 0x0)))
   t23 = concat(0x0, ((((((~(v3564) & ~(v3568)) == 1) ? 0x1 : 0x0) & ((v3768 == 1) ? 0x1 : 0x0)) | (((~(v3638) & ~(v3642)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3613) + extract<7:0>(v3606))))
   t24 = zext<?>(v3795)
   t25 = (v3796 << 0x3a)
   t26 = (v3599 & v3805)
   t27 = (v3807 | v3798)
   t28 = (v3823 ^ v3821)
   t29 = (v3825 * v3821)
   t30 = (v3836 >> 0x3c)
   t31 = (v3845 >> 0x20)
   t32 = (v3847 >> (zext<64>(extract<7:0>(v3838)) & 0x3f))
   t33 = (v3854 ^ v3832)
   t34 = (v3870 ^ v3868)
   t35 = (v3874 * v3868)
   t36 = (v3885 >> 0x3c)
   t37 = (v3894 >> 0x20)
   t38 = (v3896 >> (zext<64>(extract<7:0>(v3887)) & 0x3f))
   t39 = (v3861 * v3821)
   t40 = (v3903 ^ v3881)
   t41 = (v3914 * v3868)
   t42 = (v3910 ^ v3921)
   t43 = concat(0x0, ((v3947 == 1) ? 0x1 : 0x0))
   t44 = (v3964 ^ v3951)
   t45 = (v3966 * v3951)
   t46 = (v3977 >> 0x3c)
   t47 = (v3986 >> 0x20)
   t48 = (v3988 >> (zext<64>(extract<7:0>(v3979)) & 0x3f))
   t49 = (v3995 ^ v3973)
   t50 = (v4002 * v3951)
   t51 = (v4009 ^ v3921)
   t52 = concat(0x0, ((v4039 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4045)
   t54 = (v4064 ^ v4062)
   t55 = (v4066 * v4062)
   t56 = (v4077 >> 0x3c)
   t57 = (v4086 >> 0x20)
   t58 = (v4088 >> (zext<64>(extract<7:0>(v4079)) & 0x3f))
   t59 = (v4095 ^ v4073)
   t60 = (v4102 * v4062)
   t61 = (v4109 ^ v3921)
   t62 = concat(0x0, ((v4128 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v4143)
   t64 = (v4151 * v4144)
   t65 = -(v4247)
   t66 = (v4374 * v4144)
   t67 = (v4410 + v4418)
   t68 = zext<?>(v4545)
   t69 = zext<?>(v4548)
   t70 = zext<?>(v4556)
   t71 = zext<?>(v4559)
   t72 = (v4567 >> 0x15)
   t73 = zext<?>(v4576)
   t74 = zext<?>(v4579)
   t75 = zext<?>(v4621)
   t76 = (v4622 << 0x15)
   t77 = (v4560 | v4632)
   t78 = zext<?>(v4646)
   t79 = (v4654 >> 0x2a)
   t80 = zext<?>(v4663)
   t81 = zext<?>(v4666)
   t82 = (v4753 & v4639)
   t83 = zext<?>(v4762)
   t84 = zext<?>(v4771)
   t85 = (v4763 << 0x2a)
   t86 = (v4755 | v4779)
   t87 = (v4543 >> 0x3f)
   t88 = zext<?>(v4807)
   t89 = concat(extract<63:8>(v4779), 0x0)
   t90 = concat(extract<63:8>(v4772), 0x1)
   t91 = concat(extract<63:8>(v4772), 0x0)
   t92 = concat(extract<63:8>(v4772), extract<7:0>(v4800))
   t93 = zext<?>(v4870)
   t94 = (v4871 << 0x3f)
   t95 = ((extract<0:0>((v4786 >> 0x3f)) == 0) ? v4786 : (v4786 & (v4786 - 0x8000000000000000)))
   t96 = (v4881 | v4873)
   t97 = (v5061 * v4144)
   t98 = (v5099 + v5069)
   t99 = (v5316 ^ v5312)
  t100 = (v5318 * v5312)
  t101 = (v5329 >> 0x3c)
  t102 = (v5338 >> 0x20)
  t103 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
  t104 = (v5356 ^ v5354)
  t105 = (v5360 * v5354)
  t106 = (v5371 >> 0x3c)
  t107 = (v5380 >> 0x20)
  t108 = (v5382 >> (zext<64>(extract<7:0>(v5373)) & 0x3f))
  t109 = (v5347 ^ v5325)
  t110 = (v5396 * v5312)
  t111 = (v5389 ^ v5367)
  t112 = (v5407 * v5354)
  t113 = (v5414 ^ v5403)
  t114 = (v5425 + v5418)
  t115 = (v5437 ^ v5435)
  t116 = (v5439 * v5435)
  t117 = (v5450 >> 0x3c)
  t118 = (v5459 >> 0x20)
  t119 = (v5461 >> (zext<64>(extract<7:0>(v5452)) & 0x3f))
  t120 = (v5468 ^ v5446)
  t121 = (v5475 * v5435)
  t122 = (v5482 ^ v5403)
  t123 = (v5493 ^ v5486)
  t124 = (v5504 ^ v5502)
  t125 = (v5506 * v5502)
  t126 = (v5517 >> 0x3c)
  t127 = (v5526 >> 0x20)
  t128 = (v5528 >> (zext<64>(extract<7:0>(v5519)) & 0x3f))
  t129 = (v5535 ^ v5513)
  t130 = (v5542 * v5502)
  t131 = (v5549 ^ v5403)
  t132 = (v5560 ^ v5553)
  t133 = (v5562 | v5495)
  t134 = concat(0x0, ((v5581 == 1) ? 0x1 : 0x0))
  t135 = (v5587 ^ v5585)
  t136 = (v5589 * v5585)
  t137 = (v5600 >> 0x3c)
  t138 = (v5609 >> 0x20)
  t139 = (v5611 >> (zext<64>(extract<7:0>(v5602)) & 0x3f))
  t140 = (v5618 ^ v5596)
  t141 = (v5625 * v5585)
  t142 = (v5632 ^ v5403)
  t143 = concat(0x0, ((v5651 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5657)
  t145 = (v5427 * v5665)
  t146 = (v5731 - v5738)
  t147 = (v5750 + v5742)
  t148 = (v5760 + v5738)
  t149 = (v6059 - v5806)
  t150 = (v6160 - v5806)
  t151 = (v6178 + v6170)
  t152 = (v6488 - v6248)
  t153 = (v6538 ^ v6536)
  t154 = (v6540 * v6536)
  t155 = (v6551 >> 0x3c)
  t156 = (v6560 >> 0x20)
  t157 = (v6562 >> (zext<64>(extract<7:0>(v6553)) & 0x3f))
  t158 = (v6569 ^ v6547)
  t159 = (v6576 * v6536)
  t160 = (v6583 ^ v3921)
  t161 = (v6587 - v6594)
  t162 = (v6610 + v6602)
  t163 = (v6594 + v3659)
  t164 = (v6628 + v6620)
  t165 = (v6673 | v5658)
  t166 = (v6814 - v6807)
  t167 = (v6824 + v6816)
  t168 = (v6884 * v6834)
  t169 = (v6908 * v6826)
  t170 = (v6921 + v6915)
  t171 = -(v6956)
  t172 = (v6958 * v6675)
  t173 = (v6966 + v6956)
  t174 = -(v6970)
  t175 = (v7082 * v6882)
  t176 = (v7088 + v7084)
  t177 = (v7108 - v6886)
  t178 = (v7122 ^ v7118)
  t179 = (v7124 * v7118)
  t180 = (v7135 >> 0x3c)
  t181 = (v7144 >> 0x20)
  t182 = (v7146 >> (zext<64>(extract<7:0>(v7137)) & 0x3f))
  t183 = (v7090 + v7110)
  t184 = (v7120 ^ v7168)
  t185 = (v7170 * v7168)
  t186 = (v7181 >> 0x3c)
  t187 = (v7190 >> 0x20)
  t188 = (v7192 >> (zext<64>(extract<7:0>(v7183)) & 0x3f))
  t189 = (v7153 ^ v7131)
  t190 = (v7206 * v7118)
  t191 = (v7199 ^ v7177)
  t192 = (v7217 * v7168)
  t193 = (v7224 ^ v7213)
  t194 = (v7235 ^ v7228)
  t195 = (v7244 + v7237)
  t196 = zext<?>(v7258)
  t197 = zext<?>(v7263)
  t198 = zext<?>(v7271)
  t199 = zext<?>(v7274)
  t200 = (v7282 >> 0x1d)
  t201 = zext<?>(v7291)
  t202 = zext<?>(v7294)
  t203 = (v7304 >> 0x1d)
  t204 = concat(0x0, (((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v7330)
  t206 = zext<?>(v7339)
  t207 = zext<?>(v7348)
  t208 = (v7340 << 0x1d)
  t209 = (v7275 | v7356)
  t210 = (v6882 >> 0x3a)
  t211 = (v7246 >> 0x3a)
  t212 = concat(extract<63:8>(v7377), (extract<7:0>(v7377) + extract<7:0>(v7370)))
  t213 = concat(extract<63:8>(v7356), (((~(v7394) & ~(v7398)) == 1) ? 0x1 : 0x0))
  t214 = concat(extract<63:8>(v7331), ((v7472 == 1) ? 0x1 : 0x0))
  t215 = concat(0x0, ((((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0) & ((v7472 == 1) ? 0x1 : 0x0)))
  t216 = concat(0x0, (((((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0) & ((v7472 == 1) ? 0x1 : 0x0)) | (((~(v7394) & ~(v7398)) == 1) ? 0x1 : 0x0)))
  t217 = concat(0x0, ((((((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0) & ((v7472 == 1) ? 0x1 : 0x0)) | (((~(v7394) & ~(v7398)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7377) + extract<7:0>(v7370))))
  t218 = (v7363 & v7498)
  t219 = -(v6886)
  t220 = (v7517 + v7500)
  t221 = zext<?>(v7534)
  t222 = (v7535 << 0x3a)
  t223 = (v7525 + v7537)
  t224 = (v7605 * v6675)
  t225 = (v7619 - v7613)
  t226 = (v7627 - v7613)
  t227 = (v7100 - v7613)
  t228 = (v7680 + v7673)
  t229 = (v7712 + v7704)
  t230 = (v7828 * v7830)
  t231 = (v7836 * v7830)
  t232 = (v7842 + v7838)
  t233 = (v7838 - v7852)
  t234 = (v7864 + v7856)
  t235 = (v7886 + v7878)
  t236 = (v7908 + v7900)
  t237 = (v7930 + v7922)
  t238 = (v7832 + v3724)
  t239 = (v7944 + v7852)
  t240 = (v7992 + v7984)
  t241 = (v7994 + v7402)
  t242 = (v8280 + v8094)
  t243 = extract<63:56>(v2048)
  t244 = extract<55:48>(v2048)
  t245 = extract<47:40>(v2048)
  t246 = extract<39:32>(v2048)
  t247 = extract<31:24>(v2048)
  t248 = extract<23:16>(v2048)
  t249 = extract<15:8>(v2048)
  t250 = extract<63:56>(v2050)
  t251 = extract<55:48>(v2050)
  t252 = extract<47:40>(v2050)
  t253 = extract<39:32>(v2050)
  t254 = extract<31:24>(v2050)
  t255 = extract<23:16>(v2050)
  t256 = extract<15:8>(v2050)
  t257 = extract<63:56>(v2054)
  t258 = extract<55:48>(v2054)
  t259 = extract<47:40>(v2054)
  t260 = extract<39:32>(v2054)
  t261 = extract<31:24>(v2054)
  t262 = extract<23:16>(v2054)
  t263 = extract<15:8>(v2054)
  t264 = extract<63:56>(v2058)
  t265 = extract<55:48>(v2058)
  t266 = extract<47:40>(v2058)
  t267 = extract<39:32>(v2058)
  t268 = extract<31:24>(v2058)
  t269 = extract<23:16>(v2058)
  t270 = extract<15:8>(v2058)
  t271 = extract<63:56>(v2056)
  t272 = extract<55:48>(v2056)
  t273 = extract<47:40>(v2056)
  t274 = extract<39:32>(v2056)
  t275 = extract<31:24>(v2056)
  t276 = extract<23:16>(v2056)
  t277 = extract<15:8>(v2056)
  t278 = extract<63:56>(v2051)
  t279 = extract<55:48>(v2051)
  t280 = extract<47:40>(v2051)
  t281 = extract<39:32>(v2051)
  t282 = extract<31:24>(v2051)
  t283 = extract<23:16>(v2051)
  t284 = extract<15:8>(v2051)
  t285 = extract<63:56>(v2053)
  t286 = extract<55:48>(v2053)
  t287 = extract<47:40>(v2053)
  t288 = extract<39:32>(v2053)
  t289 = extract<31:24>(v2053)
  t290 = extract<23:16>(v2053)
  t291 = extract<15:8>(v2053)
  t292 = extract<63:56>(v2055)
  t293 = extract<55:48>(v2055)
  t294 = extract<47:40>(v2055)
  t295 = extract<39:32>(v2055)
  t296 = extract<31:24>(v2055)
  t297 = extract<23:16>(v2055)
  t298 = extract<15:8>(v2055)
  t299 = extract<63:56>(v2057)
  t300 = extract<55:48>(v2057)
  t301 = extract<47:40>(v2057)
  t302 = extract<39:32>(v2057)
  t303 = extract<31:24>(v2057)
  t304 = extract<23:16>(v2057)
  t305 = extract<15:8>(v2057)
  t306 = extract<63:56>(v2403)
  t307 = extract<55:48>(v2403)
  t308 = extract<47:40>(v2403)
  t309 = extract<39:32>(v2403)
  t310 = extract<31:24>(v2403)
  t311 = extract<23:16>(v2403)
  t312 = extract<15:8>(v2403)
  t313 = extract<63:56>(v2059)
  t314 = extract<55:48>(v2059)
  t315 = extract<47:40>(v2059)
  t316 = extract<39:32>(v2059)
  t317 = extract<31:24>(v2059)
  t318 = extract<23:16>(v2059)
  t319 = extract<15:8>(v2059)
  t320 = extract<63:56>(v2049)
  t321 = extract<55:48>(v2049)
  t322 = extract<47:40>(v2049)
  t323 = extract<39:32>(v2049)
  t324 = extract<31:24>(v2049)
  t325 = extract<23:16>(v2049)
  t326 = extract<15:8>(v2049)
  t327 = extract<63:56>(v3472)
  t328 = extract<55:48>(v3472)
  t329 = extract<47:40>(v3472)
  t330 = extract<39:32>(v3472)
  t331 = extract<31:24>(v3472)
  t332 = extract<23:16>(v3472)
  t333 = extract<15:8>(v3472)
  t334 = extract<31:0>(v3485)
  t335 = (v3491 & 0x1fffffff)
  t336 = extract<31:0>((v3502 + v3485))
  t337 = (v3504 & 0x1fffffff)
  t338 = extract<63:56>(v3502)
  t339 = extract<55:48>(v3502)
  t340 = extract<47:40>(v3502)
  t341 = extract<39:32>(v3502)
  t342 = extract<31:24>(v3502)
  t343 = extract<23:16>(v3502)
  t344 = extract<15:8>(v3502)
  t345 = extract<31:0>(v3537)
  t346 = (v3544 & 0x1fffffff)
  t347 = (v3494 - v3507)
  t348 = (extract<31:0>(v3528) + extract<31:0>(v3570))
  t349 = (extract<31:0>(v3537) + v3572)
  t350 = (v3581 & 0x1fffffff)
  t351 = (v3547 - v3628)
  t352 = extract<63:56>(v3672)
  t353 = extract<55:48>(v3672)
  t354 = extract<47:40>(v3672)
  t355 = extract<39:32>(v3672)
  t356 = extract<31:24>(v3672)
  t357 = extract<23:16>(v3672)
  t358 = extract<15:8>(v3672)
  t359 = extract<63:56>(v3685)
  t360 = extract<55:48>(v3685)
  t361 = extract<47:40>(v3685)
  t362 = extract<39:32>(v3685)
  t363 = extract<31:24>(v3685)
  t364 = extract<23:16>(v3685)
  t365 = extract<15:8>(v3685)
  t366 = extract<63:56>(v3711)
  t367 = extract<55:48>(v3711)
  t368 = extract<47:40>(v3711)
  t369 = extract<39:32>(v3711)
  t370 = extract<31:24>(v3711)
  t371 = extract<23:16>(v3711)
  t372 = extract<15:8>(v3711)
  t373 = (v3572 & 0x1fffffff)
  t374 = ((((((~(v3564) & ~(v3568)) == 1) ? 0x1 : 0x0) & ((v3768 == 1) ? 0x1 : 0x0)) | (((~(v3638) & ~(v3642)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3613) + extract<7:0>(v3606)))
  t375 = zext<?>(v3794)
  t376 = (v3925 - v3932)
  t377 = extract<63:56>(v3872)
  t378 = extract<55:48>(v3872)
  t379 = extract<47:40>(v3872)
  t380 = extract<39:32>(v3872)
  t381 = extract<31:24>(v3872)
  t382 = extract<23:16>(v3872)
  t383 = extract<15:8>(v3872)
  t384 = extract<63:56>(v3921)
  t385 = extract<55:48>(v3921)
  t386 = extract<47:40>(v3921)
  t387 = extract<39:32>(v3921)
  t388 = extract<31:24>(v3921)
  t389 = extract<23:16>(v3921)
  t390 = extract<15:8>(v3921)
  t391 = (v4013 - v4031)
  t392 = (extract<31:0>(v4043) & extract<31:0>(v3949))
  t393 = extract<31:24>(v4045)
  t394 = extract<23:16>(v4045)
  t395 = extract<15:8>(v4045)
  t396 = (v4113 - v4120)
  t397 = ((v4128 == 1) ? 0x1 : 0x0)
  t398 = extract<31:0>(v4132)
  t399 = (v4045 & extract<31:0>(v4132))
  t400 = extract<63:56>(v4144)
  t401 = extract<55:48>(v4144)
  t402 = extract<47:40>(v4144)
  t403 = extract<39:32>(v4144)
  t404 = extract<31:24>(v4143)
  t405 = extract<23:16>(v4143)
  t406 = extract<15:8>(v4143)
  t407 = extract<63:56>(v4261)
  t408 = extract<55:48>(v4261)
  t409 = extract<47:40>(v4261)
  t410 = extract<39:32>(v4261)
  t411 = extract<31:24>(v4261)
  t412 = extract<23:16>(v4261)
  t413 = extract<15:8>(v4261)
  t414 = extract<31:0>(v4543)
  t415 = (v4545 & 0x1fffff)
  t416 = (v4556 & 0x1fffff)
  t417 = extract<31:0>(v4569)
  t418 = (v4576 & 0x1fffff)
  t419 = (v4621 & 0x1fffff)
  t420 = extract<31:0>(v4656)
  t421 = (v4663 & 0x1fffff)
  t422 = (0x1fffff & v4762)
  t423 = extract<31:0>(v4800)
  t424 = extract<7:0>(v4800)
  t425 = zext<?>(v4869)
  t426 = extract<63:56>(v4883)
  t427 = extract<55:48>(v4883)
  t428 = extract<47:40>(v4883)
  t429 = extract<39:32>(v4883)
  t430 = extract<31:24>(v4883)
  t431 = extract<23:16>(v4883)
  t432 = extract<15:8>(v4883)
  t433 = (v5636 - v5643)
  t434 = (extract<31:0>(v5655) & extract<31:0>(v5583))
  t435 = extract<63:56>(v5658)
  t436 = extract<55:48>(v5658)
  t437 = extract<47:40>(v5658)
  t438 = extract<39:32>(v5658)
  t439 = extract<31:24>(v5657)
  t440 = extract<23:16>(v5657)
  t441 = extract<15:8>(v5657)
  t442 = extract<63:56>(v6642)
  t443 = extract<55:48>(v6642)
  t444 = extract<47:40>(v6642)
  t445 = extract<39:32>(v6642)
  t446 = extract<31:24>(v6642)
  t447 = extract<23:16>(v6642)
  t448 = extract<15:8>(v6642)
  t449 = extract<63:56>(v6675)
  t450 = extract<55:48>(v6675)
  t451 = extract<47:40>(v6675)
  t452 = extract<39:32>(v6675)
  t453 = extract<31:24>(v6675)
  t454 = extract<23:16>(v6675)
  t455 = extract<15:8>(v6675)
  t456 = extract<63:56>(v6929)
  t457 = extract<55:48>(v6929)
  t458 = extract<47:40>(v6929)
  t459 = extract<39:32>(v6929)
  t460 = extract<31:24>(v6929)
  t461 = extract<23:16>(v6929)
  t462 = extract<15:8>(v6929)
  t463 = extract<31:0>(v6882)
  t464 = (v7258 & 0x1fffffff)
  t465 = extract<31:0>((v6882 + v7246))
  t466 = (v7271 & 0x1fffffff)
  t467 = extract<31:0>(v7284)
  t468 = (v7291 & 0x1fffffff)
  t469 = (v7263 - v7274)
  t470 = (extract<31:0>(v7306) + extract<31:0>(v7328))
  t471 = (extract<31:0>(v7284) + v7330)
  t472 = (0x1fffffff & v7339)
  t473 = (v7294 - v7348)
  t474 = extract<63:56>(v7402)
  t475 = extract<55:48>(v7402)
  t476 = extract<47:40>(v7402)
  t477 = extract<39:32>(v7402)
  t478 = extract<31:24>(v7402)
  t479 = extract<23:16>(v7402)
  t480 = extract<15:8>(v7402)
  t481 = extract<63:56>(v7428)
  t482 = extract<55:48>(v7428)
  t483 = extract<47:40>(v7428)
  t484 = extract<39:32>(v7428)
  t485 = extract<31:24>(v7428)
  t486 = extract<23:16>(v7428)
  t487 = extract<15:8>(v7428)
  t488 = extract<63:56>(v7043)
  t489 = extract<55:48>(v7043)
  t490 = extract<47:40>(v7043)
  t491 = extract<39:32>(v7043)
  t492 = extract<31:24>(v7043)
  t493 = extract<23:16>(v7043)
  t494 = extract<15:8>(v7043)
  t495 = (v7330 & 0x1fffffff)
  t496 = ((((((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0) & ((v7472 == 1) ? 0x1 : 0x0)) | (((~(v7394) & ~(v7398)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7377) + extract<7:0>(v7370)))
  t497 = zext<?>(v7533)
  t498 = extract<63:56>(v7584)
  t499 = extract<55:48>(v7584)
  t500 = extract<47:40>(v7584)
  t501 = extract<39:32>(v7584)
  t502 = extract<31:24>(v7584)
  t503 = extract<23:16>(v7584)
  t504 = extract<15:8>(v7584)
  t505 = extract<63:56>(v7752)
  t506 = extract<55:48>(v7752)
  t507 = extract<47:40>(v7752)
  t508 = extract<39:32>(v7752)
  t509 = extract<31:24>(v7752)
  t510 = extract<23:16>(v7752)
  t511 = extract<15:8>(v7752)
  t512 = extract<63:56>(v8074)
  t513 = extract<55:48>(v8074)
  t514 = extract<47:40>(v8074)
  t515 = extract<39:32>(v8074)
  t516 = extract<31:24>(v8074)
  t517 = extract<23:16>(v8074)
  t518 = extract<15:8>(v8074)
  t519 = extract<63:56>(v8050)
  t520 = extract<55:48>(v8050)
  t521 = extract<47:40>(v8050)
  t522 = extract<39:32>(v8050)
  t523 = extract<31:24>(v8050)
  t524 = extract<23:16>(v8050)
  t525 = extract<15:8>(v8050)
  t526 = extract<63:56>(v8058)
  t527 = extract<55:48>(v8058)
  t528 = extract<47:40>(v8058)
  t529 = extract<39:32>(v8058)
  t530 = extract<31:24>(v8058)
  t531 = extract<23:16>(v8058)
  t532 = extract<15:8>(v8058)
  t533 = extract<63:56>(v8090)
  t534 = extract<55:48>(v8090)
  t535 = extract<47:40>(v8090)
  t536 = extract<39:32>(v8090)
  t537 = extract<31:24>(v8090)
  t538 = extract<23:16>(v8090)
  t539 = extract<15:8>(v8090)
  t540 = extract<63:56>(v8088)
  t541 = extract<55:48>(v8088)
  t542 = extract<47:40>(v8088)
  t543 = extract<39:32>(v8088)
  t544 = extract<31:24>(v8088)
  t545 = extract<23:16>(v8088)
  t546 = extract<15:8>(v8088)
  t547 = extract<63:56>(v8385)
  t548 = extract<55:48>(v8385)
  t549 = extract<47:40>(v8385)
  t550 = extract<39:32>(v8385)
  t551 = extract<31:24>(v8385)
  t552 = extract<23:16>(v8385)
  t553 = extract<15:8>(v8385)
  t554 = extract<63:56>(v8412)
  t555 = extract<55:48>(v8412)
  t556 = extract<47:40>(v8412)
  t557 = extract<39:32>(v8412)
  t558 = extract<31:24>(v8412)
  t559 = extract<23:16>(v8412)
  t560 = extract<15:8>(v8412)
  t561 = extract<63:56>(v8433)
  t562 = extract<55:48>(v8433)
  t563 = extract<47:40>(v8433)
  t564 = extract<39:32>(v8433)
  t565 = extract<31:24>(v8433)
  t566 = extract<23:16>(v8433)
  t567 = extract<15:8>(v8433)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f48ceb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141659214: mov rbp, rsp
    rbp = v2770;

    // 0x14165921e: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141659226: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14165922e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14165924a: mov rdx, rax
    rdx = v2807;

    // 0x141659250: mov r15, rdx
    r15 = v2811;

    // 0x141659267: mov r10, rcx
    r10 = v2794;

    // 0x14165926a: mov rdx, rcx
    rdx = v2794;

    // 0x14165926d: xor r10, r9
    r10 = v2823;

    // 0x141659274: mov rcx, r10
    rcx = v2836;

    // 0x14165927b: mov rsi, r10
    rsi = v2836;

    // 0x141659299: mov r10, rdx
    r10 = v2827;

    // 0x14165929c: xor r10, r9
    r10 = v2884;

    // 0x1416592a3: mov rcx, r10
    rcx = v2895;

    // 0x1416592aa: mov r11, r10
    r11 = v2895;

    // 0x1416592be: mov rbx, r11
    rbx = v2931;

    // 0x1416592d8: mov r10, rdx
    r10 = v2827;

    // 0x1416592e2: xor r10, rsi
    r10 = v2953;

    // 0x1416592e9: mov rcx, r10
    rcx = v2975;

    // 0x1416592f0: mov r11, r10
    r11 = v2975;

    // 0x1416592f7: shr r11, cl
    r11 = v2990;

    // 0x141659317: or rcx, r9
    rcx = v2946;

    // 0x141659328: mov r10, rdx
    r10 = v2827;

    // 0x14165932b: xor r10, r9
    r10 = v3058;

    // 0x141659332: mov rcx, r10
    rcx = v3069;

    // 0x141659339: mov r11, r10
    r11 = v3069;

    // 0x14165935a: mov r11, r15
    r11 = v2819;

    // 0x14165936f: imul rcx, rdx
    rcx = v3139;

    // 0x141659398: mov r10, rsi
    r10 = v3188;

    // 0x1416593a6: mov rsi, r9
    rsi = v3184;

    // 0x1416593b0: mov rbx, r14
    rbx = v2792;

    // 0x1416593ba: add r8, rdi
    r8 = v3263;

    // 0x1416593e1: imul rdx, r11
    rdx = v3309;

    // 0x1416593e9: mov r9, r12
    r9 = v2673;

    // 0x1416593ec: mov r12, r10
    r12 = v3204;

    // 0x141659412: mov rdx, rbx
    rdx = v3250;

    // 0x141659457: mov rax, qword ptr [r9 + 0x150]
    rax = v2403;

    // 0x141659465: imul rcx, rax
    rcx = t1;

    // 0x14165946f: mov esi, ecx
    rsi = t2;

    // 0x141659471: and esi, r15d
    rsi = t3;

    // 0x141659474: mov rdx, qword ptr [r9 + 0x170]
    rdx = v2049;

    // 0x14165947b: lea edi, [rdx + rcx]
    rdi = t4;

    // 0x14165947e: and edi, r15d
    rdi = t5;

    // 0x141659481: mov r10, rdx
    r10 = v3502;

    // 0x14165948b: shr r10, 0x1d
    r10 = t6;

    // 0x14165948f: mov r13, rcx
    r13 = v3485;

    // 0x141659492: shr r13, 0x1d
    r13 = t7;

    // 0x141659496: mov eax, r13d
    rax = t8;

    // 0x141659499: and eax, r15d
    rax = t9;

    // 0x1416594a0: seta bl
    rbx = t10;

    // 0x1416594a3: add r10d, ebx
    r10 = t11;

    // 0x1416594a6: add r13d, r10d
    r13 = t12;

    // 0x1416594a9: mov esi, r13d
    rsi = t12;

    // 0x1416594ac: shl r13, 0x1d
    r13 = t13;

    // 0x1416594b0: or rdi, r13
    rdi = t14;

    // 0x1416594b3: shr rdx, 0x3a
    rdx = t15;

    // 0x1416594b7: shr rcx, 0x3a
    rcx = t16;

    // 0x1416594bb: add cl, dl
    rcx = t17;

    // 0x1416594bd: and esi, r15d
    rsi = t18;

    // 0x1416594c2: seta al
    rax = t19;

    // 0x1416594c5: mov rdx, r9
    rdx = v3332;

    // 0x1416594cf: mov rsi, qword ptr [r9]
    rsi = v2710;

    // 0x1416594d9: mov rsi, qword ptr [r9 + 8]
    rsi = v2048;

    // 0x1416594e1: mov rsi, qword ptr [r9 + 0x30]
    rsi = v2050;

    // 0x1416594f4: mov rsi, qword ptr [rdx + 0x88]
    rsi = v2058;

    // 0x1416594ff: mov rsi, qword ptr [rdx + 0xc0]
    rsi = v2390;

    // 0x14165952d: sete sil
    rsi = t20;

    // 0x141659531: and bl, sil
    rbx = t21;

    // 0x141659534: or bl, al
    rbx = t22;

    // 0x141659536: add bl, cl
    rbx = t23;

    // 0x141659538: movzx eax, bl
    rax = t24;

    // 0x14165953b: shl rax, 0x3a
    rax = t25;

    // 0x141659549: and rdi, rcx
    rdi = t26;

    // 0x14165954c: or rdi, rax
    rdi = t27;

    // 0x141659559: mov rax, rdi
    rax = v3814;

    // 0x14165955c: xor rax, r8
    rax = t28;

    // 0x14165955f: imul rax, r8
    rax = t29;

    // 0x141659563: mov rcx, rax
    rcx = v3832;

    // 0x141659566: shr rcx, 0x3c
    rcx = t30;

    // 0x14165956a: mov rsi, rax
    rsi = v3832;

    // 0x14165956d: shr rsi, 0x20
    rsi = t31;

    // 0x141659571: shr rsi, cl
    rsi = t32;

    // 0x141659574: xor rsi, rax
    rsi = t33;

    // 0x141659581: mov r10, rdi
    r10 = v3814;

    // 0x141659584: mov rdx, rdi
    rdx = v3814;

    // 0x141659587: xor r10, rax
    r10 = t34;

    // 0x14165958a: imul r10, rax
    r10 = t35;

    // 0x14165958e: mov rcx, r10
    rcx = v3881;

    // 0x141659591: shr rcx, 0x3c
    rcx = t36;

    // 0x141659595: mov rdi, r10
    rdi = v3881;

    // 0x141659598: shr rdi, 0x20
    rdi = t37;

    // 0x14165959c: shr rdi, cl
    rdi = t38;

    // 0x14165959f: imul rsi, r8
    rsi = t39;

    // 0x1416595a3: xor rdi, r10
    rdi = t40;

    // 0x1416595a6: imul rdi, rax
    rdi = t41;

    // 0x1416595aa: xor rsi, rdi
    rsi = t42;

    // 0x1416595bc: sete bl
    rbx = t43;

    // 0x1416595d0: mov rsi, rdx
    rsi = v3872;

    // 0x1416595d3: xor rsi, rax
    rsi = t44;

    // 0x1416595d6: imul rsi, rax
    rsi = t45;

    // 0x1416595da: mov rcx, rsi
    rcx = v3973;

    // 0x1416595dd: shr rcx, 0x3c
    rcx = t46;

    // 0x1416595e1: mov r8, rsi
    r8 = v3973;

    // 0x1416595e4: shr r8, 0x20
    r8 = t47;

    // 0x1416595e8: shr r8, cl
    r8 = t48;

    // 0x1416595eb: xor r8, rsi
    r8 = t49;

    // 0x1416595ee: imul r8, rax
    r8 = t50;

    // 0x1416595f2: xor r8, rdi
    r8 = t51;

    // 0x14165960b: sete al
    rax = t52;

    // 0x14165960e: and eax, ebx
    rax = t53;

    // 0x141659610: mov ebx, eax
    rbx = t53;

    // 0x14165961f: mov rsi, rdx
    rsi = v3872;

    // 0x141659622: xor rsi, rax
    rsi = t54;

    // 0x141659625: imul rsi, rax
    rsi = t55;

    // 0x141659629: mov rcx, rsi
    rcx = v4073;

    // 0x14165962c: shr rcx, 0x3c
    rcx = t56;

    // 0x141659630: mov r8, rsi
    r8 = v4073;

    // 0x141659633: shr r8, 0x20
    r8 = t57;

    // 0x141659637: shr r8, cl
    r8 = t58;

    // 0x14165963a: xor r8, rsi
    r8 = t59;

    // 0x14165963d: imul r8, rax
    r8 = t60;

    // 0x141659641: xor r8, rdi
    r8 = t61;

    // 0x141659656: sete al
    rax = t62;

    // 0x14165965f: mov r13d, ebx
    r13 = t53;

    // 0x141659662: and r13d, eax
    r13 = t63;

    // 0x141659665: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3434;

    // 0x141659669: imul rdx, r13
    rdx = t64;

    // 0x141659674: sub r11, r12
    r11 = v3309;

    // 0x141659677: mov rax, qword ptr [rbp - 0x20]
    rax = v3317;

    // 0x14165967e: add r11, rdx
    r11 = v4153;

    // 0x141659681: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2792;

    // 0x14165968b: add r14, r12
    r14 = v4204;

    // 0x14165968e: mov r12, qword ptr [rbp - 0x30]
    r12 = v3381;

    // 0x141659696: add r14, r11
    r14 = v4212;

    // 0x1416596aa: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3472;

    // 0x1416596b1: sub rax, rcx
    rax = t65;

    // 0x1416596b8: add rax, rcx
    rax = v4247;

    // 0x1416596d3: mov r15, qword ptr [rbp - 0x90]
    r15 = v2796;

    // 0x1416596fa: mov r10, qword ptr [rbp - 0x40]
    r10 = v3145;

    // 0x1416596fe: imul rdi, r10
    rdi = v4312;

    // 0x141659741: mov rsi, qword ptr [rbp - 8]
    rsi = v2819;

    // 0x141659745: mov rdx, rsi
    rdx = v4382;

    // 0x14165974b: mov r11, qword ptr [rbp - 0x38]
    r11 = v3184;

    // 0x141659753: sub rdx, rcx
    rdx = v4386;

    // 0x141659763: imul r9, r13
    r9 = t66;

    // 0x141659767: add r8, r9
    r8 = t67;

    // 0x14165976a: mov r9, rbx
    r9 = v4194;

    // 0x141659773: add rax, rcx
    rax = v4440;

    // 0x14165977a: add rax, r8
    rax = v4448;

    // 0x1416597a9: imul rdx, r10
    rdx = v4491;

    // 0x1416597be: add rcx, rax
    rcx = v4521;

    // 0x1416597c6: mov r14, qword ptr [rbp - 0x80]
    r14 = v3711;

    // 0x1416597ca: mov eax, r14d
    rax = t68;

    // 0x1416597cd: and eax, edi
    rax = t69;

    // 0x1416597cf: lea r9d, [rbx + r14]
    r9 = t70;

    // 0x1416597d3: and r9d, edi
    r9 = t71;

    // 0x1416597d6: mov rdx, r14
    rdx = v4543;

    // 0x1416597d9: shr rdx, 0x15
    rdx = t72;

    // 0x1416597dd: mov r11d, edx
    r11 = t73;

    // 0x1416597e0: and r11d, edi
    r11 = t74;

    // 0x1416597e3: mov r12, rbx
    r12 = v4470;

    // 0x1416597f7: add edx, r12d
    rdx = t75;

    // 0x1416597fa: mov r13d, edx
    r13 = t75;

    // 0x1416597fd: shl rdx, 0x15
    rdx = t76;

    // 0x141659801: or r9, rdx
    r9 = t77;

    // 0x141659804: and r13d, edi
    r13 = t78;

    // 0x141659807: mov rax, r14
    rax = v4543;

    // 0x14165980a: shr rax, 0x2a
    rax = t79;

    // 0x14165980e: mov r10d, eax
    r10 = t80;

    // 0x141659811: and r10d, edi
    r10 = t81;

    // 0x141659814: mov rdx, rbx
    rdx = v4470;

    // 0x141659817: mov rsi, rbx
    rsi = v4470;

    // 0x14165984e: and r13, r9
    r13 = t82;

    // 0x141659851: add eax, r12d
    rax = t83;

    // 0x141659854: and edi, eax
    rdi = t84;

    // 0x141659856: shl rax, 0x2a
    rax = t85;

    // 0x14165985a: or r13, rax
    r13 = t86;

    // 0x141659861: shr r14, 0x3f
    r14 = t87;

    // 0x141659865: xor r14d, esi
    r14 = t88;

    // 0x14165986b: seta al
    rax = t89;

    // 0x14165987b: sete dil
    rdi = t90;

    // 0x14165987f: and dil, bl
    rdi = t91;

    // 0x141659882: or dil, al
    rdi = t91;

    // 0x141659885: xor dil, r14b
    rdi = t92;

    // 0x141659888: movzx eax, dil
    rax = t93;

    // 0x14165988c: shl rax, 0x3f
    rax = t94;

    // 0x141659890: btr r13, 0x3f
    r13 = t95;

    // 0x141659895: or r13, rax
    r13 = t96;

    // 0x1416598c4: mov rsi, qword ptr [rbp - 8]
    rsi = v2819;

    // 0x1416598d0: mov r14, qword ptr [rbp - 0x40]
    r14 = v3145;

    // 0x1416598d4: imul rdx, r14
    rdx = v4935;

    // 0x1416598db: mov r8, qword ptr [rbp - 0x28]
    r8 = v2792;

    // 0x1416598e5: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3184;

    // 0x1416598ed: add rax, rcx
    rax = v4969;

    // 0x1416598fa: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2827;

    // 0x14165994d: imul rdi, qword ptr [rbp - 0xc0]
    rdi = t97;

    // 0x141659959: mov rdx, rsi
    rdx = v4933;

    // 0x14165995f: sub rdx, rcx
    rdx = v5079;

    // 0x141659962: mov rsi, rdx
    rsi = v5087;

    // 0x141659972: add rdx, rdi
    rdx = t98;

    // 0x141659978: add rax, rcx
    rax = v5115;

    // 0x14165997b: mov r13, qword ptr [rbp - 0x30]
    r13 = v3381;

    // 0x141659983: add rax, rdx
    rax = v5123;

    // 0x1416599b0: imul rdx, r14
    rdx = v5173;

    // 0x1416599e9: sub rsi, r8
    rsi = v5223;

    // 0x141659a03: add rcx, r8
    rcx = v5261;

    // 0x141659a17: add rdx, rdi
    rdx = v5279;

    // 0x141659a32: mov r9, qword ptr [rbp - 0x80]
    r9 = v3711;

    // 0x141659a36: mov rsi, r9
    rsi = v5314;

    // 0x141659a39: xor rsi, rax
    rsi = t99;

    // 0x141659a3c: imul rsi, rax
    rsi = t100;

    // 0x141659a40: mov rcx, rsi
    rcx = v5325;

    // 0x141659a43: shr rcx, 0x3c
    rcx = t101;

    // 0x141659a47: mov rdx, rsi
    rdx = v5325;

    // 0x141659a4a: shr rdx, 0x20
    rdx = t102;

    // 0x141659a4e: shr rdx, cl
    rdx = t103;

    // 0x141659a5b: mov r8, r9
    r8 = v5314;

    // 0x141659a5e: mov r11, r9
    r11 = v5314;

    // 0x141659a61: xor r8, rdi
    r8 = t104;

    // 0x141659a64: imul r8, rdi
    r8 = t105;

    // 0x141659a68: mov rcx, r8
    rcx = v5367;

    // 0x141659a6b: shr rcx, 0x3c
    rcx = t106;

    // 0x141659a6f: mov r9, r8
    r9 = v5367;

    // 0x141659a72: shr r9, 0x20
    r9 = t107;

    // 0x141659a76: shr r9, cl
    r9 = t108;

    // 0x141659a79: xor rdx, rsi
    rdx = t109;

    // 0x141659a7c: imul rdx, rax
    rdx = t110;

    // 0x141659a80: xor r9, r8
    r9 = t111;

    // 0x141659a83: imul r9, rdi
    r9 = t112;

    // 0x141659a87: xor r9, rdx
    r9 = t113;

    // 0x141659a94: add rax, r9
    rax = t114;

    // 0x141659aa1: mov rdi, r11
    rdi = v5358;

    // 0x141659aa4: xor rdi, rsi
    rdi = t115;

    // 0x141659aa7: imul rdi, rsi
    rdi = t116;

    // 0x141659aab: mov rcx, rdi
    rcx = v5446;

    // 0x141659aae: shr rcx, 0x3c
    rcx = t117;

    // 0x141659ab2: mov r8, rdi
    r8 = v5446;

    // 0x141659ab5: shr r8, 0x20
    r8 = t118;

    // 0x141659ab9: shr r8, cl
    r8 = t119;

    // 0x141659abc: xor r8, rdi
    r8 = t120;

    // 0x141659abf: imul r8, rsi
    r8 = t121;

    // 0x141659ac3: xor r8, rdx
    r8 = t122;

    // 0x141659ad0: xor rdi, r8
    rdi = t123;

    // 0x141659add: mov r8, r11
    r8 = v5358;

    // 0x141659ae0: xor r8, rsi
    r8 = t124;

    // 0x141659ae3: imul r8, rsi
    r8 = t125;

    // 0x141659ae7: mov rcx, r8
    rcx = v5513;

    // 0x141659aea: shr rcx, 0x3c
    rcx = t126;

    // 0x141659aee: mov r9, r8
    r9 = v5513;

    // 0x141659af1: shr r9, 0x20
    r9 = t127;

    // 0x141659af5: shr r9, cl
    r9 = t128;

    // 0x141659af8: xor r9, r8
    r9 = t129;

    // 0x141659afb: imul r9, rsi
    r9 = t130;

    // 0x141659aff: xor r9, rdx
    r9 = t131;

    // 0x141659b0c: xor rcx, r9
    rcx = t132;

    // 0x141659b11: or rcx, rdi
    rcx = t133;

    // 0x141659b14: sete sil
    rsi = t134;

    // 0x141659b22: mov r8, r11
    r8 = v5358;

    // 0x141659b25: xor r8, rdi
    r8 = t135;

    // 0x141659b28: imul r8, rdi
    r8 = t136;

    // 0x141659b2c: mov rcx, r8
    rcx = v5596;

    // 0x141659b2f: shr rcx, 0x3c
    rcx = t137;

    // 0x141659b33: mov r9, r8
    r9 = v5596;

    // 0x141659b36: shr r9, 0x20
    r9 = t138;

    // 0x141659b3a: shr r9, cl
    r9 = t139;

    // 0x141659b3d: xor r9, r8
    r9 = t140;

    // 0x141659b40: imul r9, rdi
    r9 = t141;

    // 0x141659b44: xor r9, rdx
    r9 = t142;

    // 0x141659b59: sete cl
    rcx = t143;

    // 0x141659b5c: and ecx, esi
    rcx = t144;

    // 0x141659b5e: mov r8, rcx
    r8 = v5658;

    // 0x141659b6f: mov rsi, r10
    rsi = v4993;

    // 0x141659b72: mov r11, r10
    r11 = v4993;

    // 0x141659b75: xor rsi, rdx
    rsi = v5678;

    // 0x141659b7c: mov rcx, rsi
    rcx = v5691;

    // 0x141659b83: mov rdi, rsi
    rdi = v5691;

    // 0x141659b98: imul rax, r8
    rax = t145;

    // 0x141659b9c: sub rdi, rax
    rdi = t146;

    // 0x141659ba9: add rdx, rdi
    rdx = t147;

    // 0x141659bac: imul rdx, r14
    rdx = v5752;

    // 0x141659bba: mov r14, qword ptr [rbp - 0x98]
    r14 = v3698;

    // 0x141659bc1: mov r8, r14
    r8 = v5766;

    // 0x141659bcb: mov rcx, r8
    rcx = v5777;

    // 0x141659bd2: mov rdi, r8
    rdi = v5777;

    // 0x141659bdc: add rdx, rax
    rdx = t148;

    // 0x141659bf0: mov r8, r14
    r8 = v5766;

    // 0x141659bfa: mov rcx, r8
    rcx = v5836;

    // 0x141659c01: mov rsi, r8
    rsi = v5836;

    // 0x141659c2c: mov r9, r14
    r9 = v5766;

    // 0x141659c36: mov rcx, r9
    rcx = v5903;

    // 0x141659c3d: mov rdi, r9
    rdi = v5903;

    // 0x141659c5b: mov r9, r14
    r9 = v5766;

    // 0x141659c5e: mov r12, r14
    r12 = v5766;

    // 0x141659c68: mov rcx, r9
    rcx = v5963;

    // 0x141659c6f: mov r10, r9
    r10 = v5963;

    // 0x141659ca0: mov r14, r15
    r14 = v4284;

    // 0x141659ca6: mov r8, rbx
    r8 = v4977;

    // 0x141659cba: sub rax, rdx
    rax = t149;

    // 0x141659cdb: mov r8, r12
    r8 = v5954;

    // 0x141659ce5: mov rcx, r8
    rcx = v6102;

    // 0x141659cec: mov r9, r8
    r9 = v6102;

    // 0x141659d04: mov rcx, r9
    rcx = v6142;

    // 0x141659d07: sub rcx, rdx
    rcx = t150;

    // 0x141659d0a: sub rcx, rax
    rcx = v6162;

    // 0x141659d17: add rsi, rcx
    rsi = t151;

    // 0x141659d1a: add rax, rdx
    rax = v5806;

    // 0x141659d2b: mov r10, r11
    r10 = v5682;

    // 0x141659d3c: mov r8, r12
    r8 = v6204;

    // 0x141659d3f: xor r8, rdx
    r8 = v6208;

    // 0x141659d46: mov rcx, r8
    rcx = v6219;

    // 0x141659d4d: mov rdi, r8
    rdi = v6219;

    // 0x141659d57: add rax, rsi
    rax = v6188;

    // 0x141659d6b: mov r8, r12
    r8 = v6204;

    // 0x141659d6e: xor r8, rsi
    r8 = v6267;

    // 0x141659d75: mov rcx, r8
    rcx = v6278;

    // 0x141659d7c: mov rdx, r8
    rdx = v6278;

    // 0x141659da7: mov r9, r12
    r9 = v6204;

    // 0x141659daa: xor r9, r8
    r9 = v6334;

    // 0x141659db1: mov rcx, r9
    rcx = v6345;

    // 0x141659db8: mov rdi, r9
    rdi = v6345;

    // 0x141659dd6: mov r9, r12
    r9 = v6204;

    // 0x141659dd9: xor r9, r8
    r9 = v6392;

    // 0x141659de0: mov rcx, r9
    rcx = v6403;

    // 0x141659de7: mov r11, r9
    r11 = v6403;

    // 0x141659e18: mov rdi, r13
    rdi = v5131;

    // 0x141659e1d: mov r9, r14
    r9 = v6035;

    // 0x141659e2d: sub rdx, rax
    rdx = t152;

    // 0x141659e5c: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3872;

    // 0x141659e63: xor rdi, rsi
    rdi = t153;

    // 0x141659e66: imul rdi, rsi
    rdi = t154;

    // 0x141659e6a: mov rcx, rdi
    rcx = v6547;

    // 0x141659e6d: shr rcx, 0x3c
    rcx = t155;

    // 0x141659e71: mov r8, rdi
    r8 = v6547;

    // 0x141659e74: shr r8, 0x20
    r8 = t156;

    // 0x141659e78: shr r8, cl
    r8 = t157;

    // 0x141659e7b: xor r8, rdi
    r8 = t158;

    // 0x141659e7e: imul r8, rsi
    r8 = t159;

    // 0x141659e82: xor r8, qword ptr [rbp - 0x60]
    r8 = t160;

    // 0x141659e86: add rdx, rax
    rdx = v6248;

    // 0x141659e89: sub r8, rdx
    r8 = t161;

    // 0x141659e96: add rax, r8
    rax = t162;

    // 0x141659e99: add rdx, qword ptr [rbp - 0xb0]
    rdx = t163;

    // 0x141659eaa: add rcx, rdx
    rcx = t164;

    // 0x141659eb1: add rcx, rax
    rcx = v6630;

    // 0x141659eb8: mov rsi, r10
    rsi = v6202;

    // 0x141659ebb: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4470;

    // 0x141659ebf: sub rdi, r10
    rdi = v6663;

    // 0x141659ec2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3145;

    // 0x141659ec6: or rcx, qword ptr [rbp - 0x18]
    rcx = t165;

    // 0x141659ece: mov r10, qword ptr [rbp - 8]
    r10 = v6041;

    // 0x141659ed2: or rcx, r10
    rcx = v6675;

    // 0x141659ed5: mov rax, rcx
    rax = v6695;

    // 0x141659edc: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3672;

    // 0x141659ee0: sub rdx, rsi
    rdx = v6708;

    // 0x141659ee3: sub rdx, rax
    rdx = v6710;

    // 0x141659ee6: sub rdi, rax
    rdi = v6665;

    // 0x141659ee9: add rax, rsi
    rax = v6661;

    // 0x141659eec: mov r8, r15
    r8 = v6084;

    // 0x141659eef: or r8, rbx
    r8 = v6498;

    // 0x141659efa: add rax, rdx
    rax = v6762;

    // 0x141659efd: sub rdi, rdx
    rdi = v6726;

    // 0x141659f04: add rdi, rax
    rdi = v6766;

    // 0x141659f18: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3685;

    // 0x141659f1c: sub rdi, rax
    rdi = t166;

    // 0x141659f29: add rdx, rdi
    rdx = t167;

    // 0x141659f2c: or rcx, r15
    rcx = v6695;

    // 0x141659f51: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3472;

    // 0x141659f58: lea r11, [r9 + r8]
    r11 = v6882;

    // 0x141659f5c: imul r11, rcx
    r11 = t168;

    // 0x141659f60: or rcx, rbx
    rcx = v6834;

    // 0x141659f67: or rcx, r13
    rcx = v6890;

    // 0x141659f6a: imul rcx, rdx
    rcx = t169;

    // 0x141659f7b: add rdx, rcx
    rdx = t170;

    // 0x141659f8c: mov rcx, rsi
    rcx = v6661;

    // 0x141659f93: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4883;

    // 0x141659f97: sub rcx, rdx
    rcx = t171;

    // 0x141659f9a: imul rcx, qword ptr [rbp - 0x10]
    rcx = t172;

    // 0x141659f9f: add rcx, rdx
    rcx = t173;

    // 0x141659fa2: or r15, r10
    r15 = v6693;

    // 0x141659fa5: sub rax, rcx
    rax = t174;

    // 0x141659fac: sub r12, rcx
    r12 = t174;

    // 0x141659faf: add rcx, rax
    rcx = v6970;

    // 0x141659fb2: sub r12, rax
    r12 = v6997;

    // 0x141659fb5: or r13, rbx
    r13 = v6498;

    // 0x141659fc0: add r12, rcx
    r12 = v7005;

    // 0x141659fc3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3737;

    // 0x141659fd9: add rdx, rcx
    rdx = v7051;

    // 0x141659fea: imul rax, r8
    rax = t175;

    // 0x141659ff8: add r15, rax
    r15 = t176;

    // 0x141659ffb: mov r10, rdi
    r10 = v6854;

    // 0x14165a001: mov rsi, r10
    rsi = v7100;

    // 0x14165a004: sub rsi, r11
    rsi = t177;

    // 0x14165a011: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3872;

    // 0x14165a018: mov r13, rdi
    r13 = v7120;

    // 0x14165a01b: xor r13, r14
    r13 = t178;

    // 0x14165a01e: imul r13, r14
    r13 = t179;

    // 0x14165a022: mov rcx, r13
    rcx = v7131;

    // 0x14165a025: shr rcx, 0x3c
    rcx = t180;

    // 0x14165a029: mov rdx, r13
    rdx = v7131;

    // 0x14165a02c: shr rdx, 0x20
    rdx = t181;

    // 0x14165a030: shr rdx, cl
    rdx = t182;

    // 0x14165a033: add r15, rsi
    r15 = t183;

    // 0x14165a040: xor rdi, rsi
    rdi = t184;

    // 0x14165a043: imul rdi, rsi
    rdi = t185;

    // 0x14165a047: mov rcx, rdi
    rcx = v7177;

    // 0x14165a04a: shr rcx, 0x3c
    rcx = t186;

    // 0x14165a04e: mov rax, rdi
    rax = v7177;

    // 0x14165a051: shr rax, 0x20
    rax = t187;

    // 0x14165a055: shr rax, cl
    rax = t188;

    // 0x14165a058: xor rdx, r13
    rdx = t189;

    // 0x14165a05b: imul rdx, r14
    rdx = t190;

    // 0x14165a05f: xor rax, rdi
    rax = t191;

    // 0x14165a062: imul rax, rsi
    rax = t192;

    // 0x14165a066: xor rax, rdx
    rax = t193;

    // 0x14165a073: xor rcx, rax
    rcx = t194;

    // 0x14165a080: add r13, rcx
    r13 = t195;

    // 0x14165a087: mov r14d, r8d
    r14 = t196;

    // 0x14165a08f: and r14d, edx
    r14 = t197;

    // 0x14165a092: lea esi, [r8 + r13]
    rsi = t198;

    // 0x14165a096: and esi, edx
    rsi = t199;

    // 0x14165a098: mov rax, r8
    rax = v6882;

    // 0x14165a09b: shr rax, 0x1d
    rax = t200;

    // 0x14165a09f: mov ebx, eax
    rbx = t201;

    // 0x14165a0a1: and ebx, edx
    rbx = t202;

    // 0x14165a0a8: mov rdx, r13
    rdx = v7246;

    // 0x14165a0ab: shr rdx, 0x1d
    rdx = t203;

    // 0x14165a0b4: seta cl
    rcx = t204;

    // 0x14165a0b7: add edx, ecx
    rdx = t205;

    // 0x14165a0b9: add eax, edx
    rax = t206;

    // 0x14165a0bb: and edi, eax
    rdi = t207;

    // 0x14165a0bd: shl rax, 0x1d
    rax = t208;

    // 0x14165a0c1: or rsi, rax
    rsi = t209;

    // 0x14165a0c4: shr r8, 0x3a
    r8 = t210;

    // 0x14165a0c8: shr r13, 0x3a
    r13 = t211;

    // 0x14165a0cc: add r13b, r8b
    r13 = t212;

    // 0x14165a0d1: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3332;

    // 0x14165a0d8: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6642;

    // 0x14165a0df: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6786;

    // 0x14165a0e7: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6929;

    // 0x14165a0f6: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7063;

    // 0x14165a101: seta al
    rax = t213;

    // 0x14165a10a: sete dl
    rdx = t214;

    // 0x14165a10d: and cl, dl
    rcx = t215;

    // 0x14165a10f: or cl, al
    rcx = t216;

    // 0x14165a111: add cl, r13b
    rcx = t217;

    // 0x14165a11e: and rsi, rax
    rsi = t218;

    // 0x14165a121: mov rdx, r9
    rdx = v6863;

    // 0x14165a124: sub rdx, r15
    rdx = v7507;

    // 0x14165a127: sub rdx, r11
    rdx = t219;

    // 0x14165a12a: add rdx, rsi
    rdx = t220;

    // 0x14165a12d: movzx eax, cl
    rax = t221;

    // 0x14165a130: shl rax, 0x3a
    rax = t222;

    // 0x14165a134: add rdx, rax
    rdx = t223;

    // 0x14165a145: add r11, rax
    r11 = v6886;

    // 0x14165a148: add r11, r15
    r11 = v7562;

    // 0x14165a14b: mov r8, qword ptr [rbp - 0x58]
    r8 = v6529;

    // 0x14165a153: add r11, rdx
    r11 = v7570;

    // 0x14165a15d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3698;

    // 0x14165a164: add rdx, r9
    rdx = v7603;

    // 0x14165a167: imul rdx, qword ptr [rbp - 0x10]
    rdx = t224;

    // 0x14165a16c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3711;

    // 0x14165a170: add rcx, r9
    rcx = v7617;

    // 0x14165a173: add r9, qword ptr [rbp - 0xd8]
    r9 = v3502;

    // 0x14165a17a: sub rcx, rdx
    rcx = t225;

    // 0x14165a17d: mov rdi, qword ptr [rbp - 8]
    rdi = v6041;

    // 0x14165a185: sub r9, rdx
    r9 = t226;

    // 0x14165a188: sub r9, rcx
    r9 = v7649;

    // 0x14165a18b: mov rsi, rcx
    rsi = v7645;

    // 0x14165a1a4: sub r10, rdx
    r10 = t227;

    // 0x14165a1a7: add r10, rcx
    r10 = t228;

    // 0x14165a1aa: sub r10, rsi
    r10 = v7688;

    // 0x14165a1ad: sub r10, r9
    r10 = v7696;

    // 0x14165a1ba: add rcx, r10
    rcx = t229;

    // 0x14165a1bd: add rdx, rax
    rdx = v7613;

    // 0x14165a1c0: add rdx, rsi
    rdx = v7722;

    // 0x14165a1c3: add rdx, r9
    rdx = v7730;

    // 0x14165a1ca: mov r10, r8
    r10 = v7578;

    // 0x14165a1cd: add rdx, rcx
    rdx = v7738;

    // 0x14165a1e1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6142;

    // 0x14165a1ef: mov rdx, rcx
    rdx = v7783;

    // 0x14165a1ff: mov r9, qword ptr [rbp - 0x50]
    r9 = v6498;

    // 0x14165a207: add rcx, rax
    rcx = v7795;

    // 0x14165a21b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5658;

    // 0x14165a21f: imul rax, rcx
    rax = t230;

    // 0x14165a22d: imul rdx, rcx
    rdx = t231;

    // 0x14165a23b: add rcx, rdx
    rcx = t232;

    // 0x14165a23e: imul rcx, qword ptr [rbp - 0x40]
    rcx = v7844;

    // 0x14165a243: sub rdx, rcx
    rdx = t233;

    // 0x14165a250: add rsi, rdx
    rsi = t234;

    // 0x14165a257: sub rdx, rsi
    rdx = v7856;

    // 0x14165a264: add rdi, rdx
    rdi = t235;

    // 0x14165a26c: sub rdx, rdi
    rdx = v7878;

    // 0x14165a279: add r8, rdx
    r8 = t236;

    // 0x14165a280: sub rdx, r8
    rdx = v7900;

    // 0x14165a28d: add r9, rdx
    r9 = t237;

    // 0x14165a294: add rax, qword ptr [rbp - 0xb8]
    rax = t238;

    // 0x14165a29b: add rax, rcx
    rax = t239;

    // 0x14165a29e: add rax, rsi
    rax = v7952;

    // 0x14165a2a1: add rax, rdi
    rax = v7960;

    // 0x14165a2a4: add rax, r8
    rax = v7968;

    // 0x14165a2a7: add rax, r9
    rax = v7976;

    // 0x14165a2b4: add rcx, rax
    rcx = t240;

    // 0x14165a2b7: add rcx, rbx
    rcx = t241;

    // 0x14165a2ba: mov r12, r14
    r12 = v7400;

    // 0x14165a2c4: pop rbp
    rbp = v2057;

    // 0x1404129e2: mov rsp, r12
    rsp = v8010;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7415;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7428;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7043;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7452;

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
    rbx = v7584;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7752;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v8038;

    // 0x1401b0df3: mov r8, rcx
    r8 = v8038;

    // 0x1401b0dfa: mov r14, r8
    r14 = v8190;

    // 0x1401b0e01: mov rcx, r8
    rcx = v8190;

    // 0x1401b0e08: mov r15, r14
    r15 = v8196;

    // 0x1401b0e17: xor r15, r8
    r15 = v8214;

    // 0x1401b0e1e: xor r15, rsi
    r15 = v8236;

    // 0x1401b0e24: xor r14, r8
    r14 = v8247;

    // 0x1401b0e2b: xor r14, rsi
    r14 = v8261;

    // 0x1401b0e46: xor rax, rcx
    rax = v8278;

    // 0x1401b0e51: sub r8, rcx
    r8 = v8289;

    // 0x1401b0e89: xor r8, rcx
    r8 = v8343;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t242;

    // 0x1401b0ec8: xor r8, rcx
    r8 = v8395;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v8397;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v8385;

    // 0x14027c200: mov rax, rcx
    rax = v8412;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = 0xb05aba12049f1208;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t243;
    *(uint8_t*)0x7fff001fee4e = t244;
    *(uint8_t*)0x7fff001fee4d = t245;
    *(uint8_t*)0x7fff001fee4c = t246;
    *(uint8_t*)0x7fff001fee4b = t247;
    *(uint8_t*)0x7fff001fee4a = t248;
    *(uint8_t*)0x7fff001fee49 = t249;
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
    *(uint8_t*)0x7fff001fee77 = t250;
    *(uint8_t*)0x7fff001fee76 = t251;
    *(uint8_t*)0x7fff001fee75 = t252;
    *(uint8_t*)0x7fff001fee74 = t253;
    *(uint8_t*)0x7fff001fee73 = t254;
    *(uint8_t*)0x7fff001fee72 = t255;
    *(uint8_t*)0x7fff001fee71 = t256;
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
    *(uint8_t*)0x7fff001fee97 = t257;
    *(uint8_t*)0x7fff001fee96 = t258;
    *(uint8_t*)0x7fff001fee95 = t259;
    *(uint8_t*)0x7fff001fee94 = t260;
    *(uint8_t*)0x7fff001fee93 = t261;
    *(uint8_t*)0x7fff001fee92 = t262;
    *(uint8_t*)0x7fff001fee91 = t263;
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
    *(uint8_t*)0x7fff001feecf = t264;
    *(uint8_t*)0x7fff001feece = t265;
    *(uint8_t*)0x7fff001feecd = t266;
    *(uint8_t*)0x7fff001feecc = t267;
    *(uint8_t*)0x7fff001feecb = t268;
    *(uint8_t*)0x7fff001feeca = t269;
    *(uint8_t*)0x7fff001feec9 = t270;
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
    *(uint8_t*)0x7fff001fee27 = t271;
    *(uint8_t*)0x7fff001fee26 = t272;
    *(uint8_t*)0x7fff001fee25 = t273;
    *(uint8_t*)0x7fff001fee24 = t274;
    *(uint8_t*)0x7fff001fee23 = t275;
    *(uint8_t*)0x7fff001fee22 = t276;
    *(uint8_t*)0x7fff001fee21 = t277;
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
    *(uint8_t*)0x7fff001fef2f = t278;
    *(uint8_t*)0x7fff001fef2e = t279;
    *(uint8_t*)0x7fff001fef2d = t280;
    *(uint8_t*)0x7fff001fef2c = t281;
    *(uint8_t*)0x7fff001fef2b = t282;
    *(uint8_t*)0x7fff001fef2a = t283;
    *(uint8_t*)0x7fff001fef29 = t284;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t285;
    *(uint8_t*)0x7fff001fef3e = t286;
    *(uint8_t*)0x7fff001fef3d = t287;
    *(uint8_t*)0x7fff001fef3c = t288;
    *(uint8_t*)0x7fff001fef3b = t289;
    *(uint8_t*)0x7fff001fef3a = t290;
    *(uint8_t*)0x7fff001fef39 = t291;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t292;
    *(uint8_t*)0x7fff001fef46 = t293;
    *(uint8_t*)0x7fff001fef45 = t294;
    *(uint8_t*)0x7fff001fef44 = t295;
    *(uint8_t*)0x7fff001fef43 = t296;
    *(uint8_t*)0x7fff001fef42 = t297;
    *(uint8_t*)0x7fff001fef41 = t298;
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
    *(uint8_t*)0x7fff001fef67 = t299;
    *(uint8_t*)0x7fff001fef66 = t300;
    *(uint8_t*)0x7fff001fef65 = t301;
    *(uint8_t*)0x7fff001fef64 = t302;
    *(uint8_t*)0x7fff001fef63 = t303;
    *(uint8_t*)0x7fff001fef62 = t304;
    *(uint8_t*)0x7fff001fef61 = t305;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t306;
    *(uint8_t*)0x7fff001fef96 = t307;
    *(uint8_t*)0x7fff001fef95 = t308;
    *(uint8_t*)0x7fff001fef94 = t309;
    *(uint8_t*)0x7fff001fef93 = t310;
    *(uint8_t*)0x7fff001fef92 = t311;
    *(uint8_t*)0x7fff001fef91 = t312;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t313;
    *(uint8_t*)0x7fff001fef9e = t314;
    *(uint8_t*)0x7fff001fef9d = t315;
    *(uint8_t*)0x7fff001fef9c = t316;
    *(uint8_t*)0x7fff001fef9b = t317;
    *(uint8_t*)0x7fff001fef9a = t318;
    *(uint8_t*)0x7fff001fef99 = t319;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t320;
    *(uint8_t*)0x7fff001fefb6 = t321;
    *(uint8_t*)0x7fff001fefb5 = t322;
    *(uint8_t*)0x7fff001fefb4 = t323;
    *(uint8_t*)0x7fff001fefb3 = t324;
    *(uint8_t*)0x7fff001fefb2 = t325;
    *(uint8_t*)0x7fff001fefb1 = t326;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140404946: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f48cfc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f48d0d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141659213: push rbp
    *(uint8_t*)0x7fff001fee37 = t299;
    *(uint8_t*)0x7fff001fee36 = t300;
    *(uint8_t*)0x7fff001fee35 = t301;
    *(uint8_t*)0x7fff001fee34 = t302;
    *(uint8_t*)0x7fff001fee33 = t303;
    *(uint8_t*)0x7fff001fee32 = t304;
    *(uint8_t*)0x7fff001fee31 = t305;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416592db: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2827;

    // 0x141659304: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v2942;

    // 0x141659357: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14165935d: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2819;

    // 0x141659373: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3145;

    // 0x141659384: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xd6da02295e2a7eb4;

    // 0x14165939b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3188;

    // 0x1416593a9: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3184;

    // 0x1416593b3: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1416593c7: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x3a;
    *(uint8_t*)0x7fff001feda6 = 0x27;
    *(uint8_t*)0x7fff001feda5 = 0x22;
    *(uint8_t*)0x7fff001feda4 = 0x37;
    *(uint8_t*)0x7fff001feda3 = 0xe6;
    *(uint8_t*)0x7fff001feda2 = 0xac;
    *(uint8_t*)0x7fff001feda1 = 0x67;
    *(uint64_t*)0x7fff001feda0 = v2796;

    // 0x1416593e5: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3317;

    // 0x141659408: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x586d86e5834811a2;

    // 0x14165940e: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3381;

    // 0x141659418: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3396;

    // 0x141659439: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3434;

    // 0x14165945e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t327;
    *(uint8_t*)0x7fff001fed8e = t328;
    *(uint8_t*)0x7fff001fed8d = t329;
    *(uint8_t*)0x7fff001fed8c = t330;
    *(uint8_t*)0x7fff001fed8b = t331;
    *(uint8_t*)0x7fff001fed8a = t332;
    *(uint8_t*)0x7fff001fed89 = t333;
    *(uint64_t*)0x7fff001fed88 = v3472;

    // 0x14165946f: mov esi, ecx
    *(bytes<0>*)<sym> = t334;

    // 0x141659471: and esi, r15d
    *(bytes<0>*)<sym> = t335;

    // 0x14165947b: lea edi, [rdx + rcx]
    *(bytes<0>*)<sym> = t336;

    // 0x14165947e: and edi, r15d
    *(bytes<0>*)<sym> = t337;

    // 0x141659484: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t338;
    *(uint8_t*)0x7fff001fed5e = t339;
    *(uint8_t*)0x7fff001fed5d = t340;
    *(uint8_t*)0x7fff001fed5c = t341;
    *(uint8_t*)0x7fff001fed5b = t342;
    *(uint8_t*)0x7fff001fed5a = t343;
    *(uint8_t*)0x7fff001fed59 = t344;
    *(uint64_t*)0x7fff001fed58 = v3502;

    // 0x141659496: mov eax, r13d
    *(bytes<0>*)<sym> = t345;

    // 0x141659499: and eax, r15d
    *(bytes<0>*)<sym> = t346;

    // 0x14165949e: cmp esi, edi
    *(bytes<0>*)<sym> = t347;

    // 0x1416594a3: add r10d, ebx
    *(bytes<0>*)<sym> = t348;

    // 0x1416594a6: add r13d, r10d
    *(bytes<0>*)<sym> = t349;

    // 0x1416594bd: and esi, r15d
    *(bytes<0>*)<sym> = t350;

    // 0x1416594c0: cmp eax, esi
    *(bytes<0>*)<sym> = t351;

    // 0x1416594c8: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v3332;

    // 0x1416594d2: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xbd;
    *(uint8_t*)0x7fff001fed86 = 0xde;
    *(uint8_t*)0x7fff001fed85 = 0x9a;
    *(uint8_t*)0x7fff001fed84 = 0x94;
    *(uint8_t*)0x7fff001fed83 = 0x6;
    *(uint8_t*)0x7fff001fed82 = 0x8a;
    *(uint8_t*)0x7fff001fed81 = 0x3f;
    *(uint64_t*)0x7fff001fed80 = v3659;

    // 0x1416594dd: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t352;
    *(uint8_t*)0x7fff001fedc6 = t353;
    *(uint8_t*)0x7fff001fedc5 = t354;
    *(uint8_t*)0x7fff001fedc4 = t355;
    *(uint8_t*)0x7fff001fedc3 = t356;
    *(uint8_t*)0x7fff001fedc2 = t357;
    *(uint8_t*)0x7fff001fedc1 = t358;
    *(uint64_t*)0x7fff001fedc0 = v3672;

    // 0x1416594e5: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t359;
    *(uint8_t*)0x7fff001fedbe = t360;
    *(uint8_t*)0x7fff001fedbd = t361;
    *(uint8_t*)0x7fff001fedbc = t362;
    *(uint8_t*)0x7fff001fedbb = t363;
    *(uint8_t*)0x7fff001fedba = t364;
    *(uint8_t*)0x7fff001fedb9 = t365;
    *(uint64_t*)0x7fff001fedb8 = v3685;

    // 0x1416594ed: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v3698;

    // 0x1416594fb: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t366;
    *(uint8_t*)0x7fff001fedb6 = t367;
    *(uint8_t*)0x7fff001fedb5 = t368;
    *(uint8_t*)0x7fff001fedb4 = t369;
    *(uint8_t*)0x7fff001fedb3 = t370;
    *(uint8_t*)0x7fff001fedb2 = t371;
    *(uint8_t*)0x7fff001fedb1 = t372;
    *(uint64_t*)0x7fff001fedb0 = v3711;

    // 0x141659506: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3724;

    // 0x141659514: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v3737;

    // 0x141659522: mov qword ptr [rsi + r8], r9
    *(uint64_t*)0x7fff001fed50 = v3698;

    // 0x141659526: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t373;

    // 0x141659538: movzx eax, bl
    *(bytes<0>*)<sym> = t374;
    *(bytes<0>*)<sym> = t375;

    // 0x1416595b9: cmp rsi, rax
    *(bytes<0>*)<sym> = t376;

    // 0x1416595c9: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t377;
    *(uint8_t*)0x7fff001fed96 = t378;
    *(uint8_t*)0x7fff001fed95 = t379;
    *(uint8_t*)0x7fff001fed94 = t380;
    *(uint8_t*)0x7fff001fed93 = t381;
    *(uint8_t*)0x7fff001fed92 = t382;
    *(uint8_t*)0x7fff001fed91 = t383;
    *(uint64_t*)0x7fff001fed90 = v3872;

    // 0x1416595f5: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t384;
    *(uint8_t*)0x7fff001fedd6 = t385;
    *(uint8_t*)0x7fff001fedd5 = t386;
    *(uint8_t*)0x7fff001fedd4 = t387;
    *(uint8_t*)0x7fff001fedd3 = t388;
    *(uint8_t*)0x7fff001fedd2 = t389;
    *(uint8_t*)0x7fff001fedd1 = t390;
    *(uint64_t*)0x7fff001fedd0 = v3921;

    // 0x141659603: cmp r8, rax
    *(bytes<0>*)<sym> = t391;

    // 0x14165960e: and eax, ebx
    *(bytes<0>*)<sym> = t392;

    // 0x141659612: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = t393;
    *(uint8_t*)0x7fff001fedda = t394;
    *(uint8_t*)0x7fff001fedd9 = t395;
    *(uint32_t*)0x7fff001fedd8 = v4045;

    // 0x14165964e: cmp r8, rax
    *(bytes<0>*)<sym> = t396;

    // 0x141659659: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t397;
    *(uint32_t*)0x7fff001fedac = t398;

    // 0x141659662: and r13d, eax
    *(bytes<0>*)<sym> = t399;

    // 0x14165966d: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t400;
    *(uint8_t*)0x7fff001fed76 = t401;
    *(uint8_t*)0x7fff001fed75 = t402;
    *(uint8_t*)0x7fff001fed74 = t403;
    *(uint8_t*)0x7fff001fed73 = t404;
    *(uint8_t*)0x7fff001fed72 = t405;
    *(uint8_t*)0x7fff001fed71 = t406;
    *(uint64_t*)0x7fff001fed70 = v4144;

    // 0x1416596c5: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001fed57 = t407;
    *(uint8_t*)0x7fff001fed56 = t408;
    *(uint8_t*)0x7fff001fed55 = t409;
    *(uint8_t*)0x7fff001fed54 = t410;
    *(uint8_t*)0x7fff001fed53 = t411;
    *(uint8_t*)0x7fff001fed52 = t412;
    *(uint8_t*)0x7fff001fed51 = t413;
    *(uint64_t*)0x7fff001fed50 = v4261;

    // 0x1416597ca: mov eax, r14d
    *(bytes<0>*)<sym> = t414;

    // 0x1416597cd: and eax, edi
    *(bytes<0>*)<sym> = t415;

    // 0x1416597cf: lea r9d, [rbx + r14]
    *(bytes<0>*)<sym> = t414;

    // 0x1416597d3: and r9d, edi
    *(bytes<0>*)<sym> = t416;

    // 0x1416597dd: mov r11d, edx
    *(bytes<0>*)<sym> = t417;

    // 0x1416597e0: and r11d, edi
    *(bytes<0>*)<sym> = t418;

    // 0x1416597ed: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416597f7: add edx, r12d
    *(bytes<0>*)<sym> = t417;

    // 0x141659804: and r13d, edi
    *(bytes<0>*)<sym> = t419;

    // 0x14165980e: mov r10d, eax
    *(bytes<0>*)<sym> = t420;

    // 0x141659811: and r10d, edi
    *(bytes<0>*)<sym> = t421;

    // 0x14165981a: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v4470;

    // 0x141659824: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14165982d: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141659851: add eax, r12d
    *(bytes<0>*)<sym> = t420;

    // 0x141659854: and edi, eax
    *(bytes<0>*)<sym> = t422;

    // 0x141659865: xor r14d, esi
    *(bytes<0>*)<sym> = t423;

    // 0x141659868: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141659874: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141659888: movzx eax, dil
    *(bytes<0>*)<sym> = t424;
    *(bytes<0>*)<sym> = t425;

    // 0x141659898: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t426;
    *(uint8_t*)0x7fff001fedee = t427;
    *(uint8_t*)0x7fff001feded = t428;
    *(uint8_t*)0x7fff001fedec = t429;
    *(uint8_t*)0x7fff001fedeb = t430;
    *(uint8_t*)0x7fff001fedea = t431;
    *(uint8_t*)0x7fff001fede9 = t432;
    *(uint64_t*)0x7fff001fede8 = v4883;

    // 0x1416598a6: mov qword ptr [rax + rcx], r13
    *(uint8_t*)0x7fff001fed57 = t426;
    *(uint8_t*)0x7fff001fed56 = t427;
    *(uint8_t*)0x7fff001fed55 = t428;
    *(uint8_t*)0x7fff001fed54 = t429;
    *(uint8_t*)0x7fff001fed53 = t430;
    *(uint8_t*)0x7fff001fed52 = t431;
    *(uint8_t*)0x7fff001fed51 = t432;
    *(uint64_t*)0x7fff001fed50 = v4883;

    // 0x141659901: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4993;

    // 0x141659a24: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v5291;

    // 0x141659b51: cmp r9, rcx
    *(bytes<0>*)<sym> = t433;

    // 0x141659b5c: and ecx, esi
    *(bytes<0>*)<sym> = t434;

    // 0x141659b61: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t435;
    *(uint8_t*)0x7fff001fee1e = t436;
    *(uint8_t*)0x7fff001fee1d = t437;
    *(uint8_t*)0x7fff001fee1c = t438;
    *(uint8_t*)0x7fff001fee1b = t439;
    *(uint8_t*)0x7fff001fee1a = t440;
    *(uint8_t*)0x7fff001fee19 = t441;
    *(uint64_t*)0x7fff001fee18 = v5658;

    // 0x141659cac: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6041;

    // 0x141659d00: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x8e;
    *(uint8_t*)0x7fff001fedfe = 0x2d;
    *(uint8_t*)0x7fff001fedfd = 0x44;
    *(uint8_t*)0x7fff001fedfc = 0xd8;
    *(uint8_t*)0x7fff001fedfb = 0xb;
    *(uint8_t*)0x7fff001fedfa = 0xc7;
    *(uint8_t*)0x7fff001fedf9 = 0x6c;
    *(uint64_t*)0x7fff001fedf8 = v6142;

    // 0x141659eb4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t442;
    *(uint8_t*)0x7fff001fedd6 = t443;
    *(uint8_t*)0x7fff001fedd5 = t444;
    *(uint8_t*)0x7fff001fedd4 = t445;
    *(uint8_t*)0x7fff001fedd3 = t446;
    *(uint8_t*)0x7fff001fedd2 = t447;
    *(uint8_t*)0x7fff001fedd1 = t448;
    *(uint64_t*)0x7fff001fedd0 = v6642;

    // 0x141659eca: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t449;
    *(uint8_t*)0x7fff001fee26 = t450;
    *(uint8_t*)0x7fff001fee25 = t451;
    *(uint8_t*)0x7fff001fee24 = t452;
    *(uint8_t*)0x7fff001fee23 = t453;
    *(uint8_t*)0x7fff001fee22 = t454;
    *(uint8_t*)0x7fff001fee21 = t455;
    *(uint64_t*)0x7fff001fee20 = v6675;

    // 0x141659ef2: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6744;

    // 0x141659f07: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6786;

    // 0x141659f2f: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6084;

    // 0x141659f4d: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x20;
    *(uint8_t*)0x7fff001fedbe = 0x4f;
    *(uint8_t*)0x7fff001fedbd = 0x90;
    *(uint8_t*)0x7fff001fedbc = 0x80;
    *(uint8_t*)0x7fff001fedbb = 0xf2;
    *(uint8_t*)0x7fff001fedba = 0x61;
    *(uint8_t*)0x7fff001fedb9 = 0xa6;
    *(uint64_t*)0x7fff001fedb8 = v6854;

    // 0x141659f63: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6529;

    // 0x141659f7e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t456;
    *(uint8_t*)0x7fff001fedc6 = t457;
    *(uint8_t*)0x7fff001fedc5 = t458;
    *(uint8_t*)0x7fff001fedc4 = t459;
    *(uint8_t*)0x7fff001fedc3 = t460;
    *(uint8_t*)0x7fff001fedc2 = t461;
    *(uint8_t*)0x7fff001fedc1 = t462;
    *(uint64_t*)0x7fff001fedc0 = v6929;

    // 0x141659fb8: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6498;

    // 0x141659fdc: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7063;

    // 0x14165a087: mov r14d, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x14165a08f: and r14d, edx
    *(bytes<0>*)<sym> = t464;

    // 0x14165a092: lea esi, [r8 + r13]
    *(bytes<0>*)<sym> = t465;

    // 0x14165a096: and esi, edx
    *(bytes<0>*)<sym> = t466;

    // 0x14165a09f: mov ebx, eax
    *(bytes<0>*)<sym> = t467;

    // 0x14165a0a1: and ebx, edx
    *(bytes<0>*)<sym> = t468;

    // 0x14165a0b1: cmp r14d, esi
    *(bytes<0>*)<sym> = t469;

    // 0x14165a0b7: add edx, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x14165a0b9: add eax, edx
    *(bytes<0>*)<sym> = t471;

    // 0x14165a0bb: and edi, eax
    *(bytes<0>*)<sym> = t472;

    // 0x14165a0cf: cmp ebx, edi
    *(bytes<0>*)<sym> = t473;

    // 0x14165a0dc: mov qword ptr [r14], rbx
    *(uint8_t*)0x7fff001fee47 = t474;
    *(uint8_t*)0x7fff001fee46 = t475;
    *(uint8_t*)0x7fff001fee45 = t476;
    *(uint8_t*)0x7fff001fee44 = t477;
    *(uint8_t*)0x7fff001fee43 = t478;
    *(uint8_t*)0x7fff001fee42 = t479;
    *(uint8_t*)0x7fff001fee41 = t480;
    *(uint64_t*)0x7fff001fee40 = v7402;

    // 0x14165a0e3: mov qword ptr [r14 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7415;

    // 0x14165a0eb: mov qword ptr [r14 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t481;
    *(uint8_t*)0x7fff001fee76 = t482;
    *(uint8_t*)0x7fff001fee75 = t483;
    *(uint8_t*)0x7fff001fee74 = t484;
    *(uint8_t*)0x7fff001fee73 = t485;
    *(uint8_t*)0x7fff001fee72 = t486;
    *(uint8_t*)0x7fff001fee71 = t487;
    *(uint64_t*)0x7fff001fee70 = v7428;

    // 0x14165a0ef: mov qword ptr [r14 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t488;
    *(uint8_t*)0x7fff001fef36 = t489;
    *(uint8_t*)0x7fff001fef35 = t490;
    *(uint8_t*)0x7fff001fef34 = t491;
    *(uint8_t*)0x7fff001fef33 = t492;
    *(uint8_t*)0x7fff001fef32 = t493;
    *(uint8_t*)0x7fff001fef31 = t494;
    *(uint64_t*)0x7fff001fef30 = v7043;

    // 0x14165a0fa: mov qword ptr [r14 + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7452;

    // 0x14165a104: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t495;

    // 0x14165a12d: movzx eax, cl
    *(bytes<0>*)<sym> = t496;
    *(bytes<0>*)<sym> = t497;

    // 0x14165a156: mov qword ptr [r14 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t498;
    *(uint8_t*)0x7fff001fef96 = t499;
    *(uint8_t*)0x7fff001fef95 = t500;
    *(uint8_t*)0x7fff001fef94 = t501;
    *(uint8_t*)0x7fff001fef93 = t502;
    *(uint8_t*)0x7fff001fef92 = t503;
    *(uint8_t*)0x7fff001fef91 = t504;
    *(uint64_t*)0x7fff001fef90 = v7584;

    // 0x14165a1d0: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t505;
    *(uint8_t*)0x7fff001fefb6 = t506;
    *(uint8_t*)0x7fff001fefb5 = t507;
    *(uint8_t*)0x7fff001fefb4 = t508;
    *(uint8_t*)0x7fff001fefb3 = t509;
    *(uint8_t*)0x7fff001fefb2 = t510;
    *(uint8_t*)0x7fff001fefb1 = t511;
    *(uint64_t*)0x7fff001fefb0 = v7752;

    // 0x14165a20a: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7809;

    // 0x1404129e5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1404129ea;

    // 0x1404129f2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x1404129f6;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t512;
    *(uint8_t*)0x7fff001feff6 = t513;
    *(uint8_t*)0x7fff001feff5 = t514;
    *(uint8_t*)0x7fff001feff4 = t515;
    *(uint8_t*)0x7fff001feff3 = t516;
    *(uint8_t*)0x7fff001feff2 = t517;
    *(uint8_t*)0x7fff001feff1 = t518;
    *(uint64_t*)0x7fff001feff0 = v8074;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t519;
    *(uint8_t*)0x7fff001fefee = t520;
    *(uint8_t*)0x7fff001fefed = t521;
    *(uint8_t*)0x7fff001fefec = t522;
    *(uint8_t*)0x7fff001fefeb = t523;
    *(uint8_t*)0x7fff001fefea = t524;
    *(uint8_t*)0x7fff001fefe9 = t525;
    *(uint64_t*)0x7fff001fefe8 = v8050;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t526;
    *(uint8_t*)0x7fff001fefe6 = t527;
    *(uint8_t*)0x7fff001fefe5 = t528;
    *(uint8_t*)0x7fff001fefe4 = t529;
    *(uint8_t*)0x7fff001fefe3 = t530;
    *(uint8_t*)0x7fff001fefe2 = t531;
    *(uint8_t*)0x7fff001fefe1 = t532;
    *(uint64_t*)0x7fff001fefe0 = v8058;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t533;
    *(uint8_t*)0x7fff001fefde = t534;
    *(uint8_t*)0x7fff001fefdd = t535;
    *(uint8_t*)0x7fff001fefdc = t536;
    *(uint8_t*)0x7fff001fefdb = t537;
    *(uint8_t*)0x7fff001fefda = t538;
    *(uint8_t*)0x7fff001fefd9 = t539;
    *(uint64_t*)0x7fff001fefd8 = v8090;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t540;
    *(uint8_t*)0x7fff001fefd6 = t541;
    *(uint8_t*)0x7fff001fefd5 = t542;
    *(uint8_t*)0x7fff001fefd4 = t543;
    *(uint8_t*)0x7fff001fefd3 = t544;
    *(uint8_t*)0x7fff001fefd2 = t545;
    *(uint8_t*)0x7fff001fefd1 = t546;
    *(uint64_t*)0x7fff001fefd0 = v8088;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v8094;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x6ce765acb79cbefe = 0x0;
    *(uint8_t*)0x6ce765acb79cbefd = 0x0;
    *(uint8_t*)0x6ce765acb79cbefc = 0x0;
    *(uint8_t*)0x6ce765acb79cbefb = 0x0;
    *(uint8_t*)0x6ce765acb79cbefa = 0x0;
    *(uint8_t*)0x6ce765acb79cbef9 = 0x0;
    *(uint8_t*)0x6ce765acb79cbef8 = 0x0;
    *(uint64_t*)0x6ce765acb79cbef7 = v8296;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xbd3692db420d234e = 0x81;
    *(uint8_t*)0xbd3692db420d234d = 0x3c;
    *(uint8_t*)0xbd3692db420d234c = 0x65;
    *(uint8_t*)0xbd3692db420d234b = 0xb;
    *(uint8_t*)0xbd3692db420d234a = 0xa7;
    *(uint8_t*)0xbd3692db420d2349 = 0x60;
    *(uint8_t*)0xbd3692db420d2348 = 0x35;
    *(uint64_t*)0xbd3692db420d2347 = 0x813c650ba76035b4;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0xb05aba12049f11c3;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0xb05aba12049f0ee3;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t547;
    *(uint8_t*)0x7fff001fefa6 = t548;
    *(uint8_t*)0x7fff001fefa5 = t549;
    *(uint8_t*)0x7fff001fefa4 = t550;
    *(uint8_t*)0x7fff001fefa3 = t551;
    *(uint8_t*)0x7fff001fefa2 = t552;
    *(uint8_t*)0x7fff001fefa1 = t553;
    *(uint64_t*)0x7fff001fefa0 = v8385;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v8437;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = 0xb0;
    *(uint8_t*)0x7fff001fef8e = 0x5a;
    *(uint8_t*)0x7fff001fef8d = 0xba;
    *(uint8_t*)0x7fff001fef8c = 0x12;
    *(uint8_t*)0x7fff001fef8b = 0x4;
    *(uint8_t*)0x7fff001fef8a = 0x9f;
    *(uint8_t*)0x7fff001fef89 = 0x12;
    *(uint64_t*)0x7fff001fef88 = v8404;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8439;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t554;
    *(uint8_t*)0x7fff001fef7e = t555;
    *(uint8_t*)0x7fff001fef7d = t556;
    *(uint8_t*)0x7fff001fef7c = t557;
    *(uint8_t*)0x7fff001fef7b = t558;
    *(uint8_t*)0x7fff001fef7a = t559;
    *(uint8_t*)0x7fff001fef79 = t560;
    *(uint64_t*)0x7fff001fef78 = v8412;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t561;
    *(uint8_t*)0x7fff001fef76 = t562;
    *(uint8_t*)0x7fff001fef75 = t563;
    *(uint8_t*)0x7fff001fef74 = t564;
    *(uint8_t*)0x7fff001fef73 = t565;
    *(uint8_t*)0x7fff001fef72 = t566;
    *(uint8_t*)0x7fff001fef71 = t567;
    *(uint64_t*)0x7fff001fef70 = v8433;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8387;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
