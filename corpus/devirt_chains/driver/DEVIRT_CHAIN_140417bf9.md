# Devirtualized pseudocode — chain driver_140417bf9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140417bf9` |
| seed | `0xc3772958baf8773a` |
| insns_emulated | `3764` |
| expected_insns | `1073` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a52` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1044 |
| raw mem_writes | 6468 |
| stmts after lifting | 2412 |
| constant-only writes before fold | 1214 |
| constant-only writes after fold  | 1214 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 654 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a54
```

## CSE common sub-expressions

```
    t1 = (v2871 - v2869)
    t2 = (v2977 - v2881)
    t3 = (v2993 + v2985)
    t4 = (v3293 - v3267)
    t5 = (v2881 + v3703)
    t6 = zext<?>(v3867)
    t7 = zext<?>(v3872)
    t8 = (v3880 >> 0x16)
    t9 = concat(0x0, ((v3909 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3917)
   t11 = (v3926 << 0x16)
   t12 = (v3873 | v3928)
   t13 = (v3942 >> 0x2c)
   t14 = concat(0x0, ((v3963 == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v3967)
   t16 = zext<?>(v3975)
   t17 = (v3976 << 0x2c)
   t18 = (v3935 & v3991)
   t19 = (v3993 | v3984)
   t20 = (v4018 - v4000)
   t21 = (v4647 ^ v4643)
   t22 = (v4649 * v4643)
   t23 = (v4660 >> 0x3c)
   t24 = (v4669 >> 0x20)
   t25 = (v4671 >> (zext<64>(extract<7:0>(v4662)) & 0x3f))
   t26 = (v4678 ^ v4656)
   t27 = (v4710 * v4643)
   t28 = (v4723 ^ v4721)
   t29 = (v4727 * v4721)
   t30 = (v4738 >> 0x3c)
   t31 = (v4747 >> 0x20)
   t32 = (v4749 >> (zext<64>(extract<7:0>(v4740)) & 0x3f))
   t33 = (v4756 ^ v4734)
   t34 = (v4763 * v4721)
   t35 = (v4717 ^ v4770)
   t36 = (v4783 ^ v4781)
   t37 = (v4785 * v4781)
   t38 = (v4796 >> 0x3c)
   t39 = (v4805 >> 0x20)
   t40 = (v4807 >> (zext<64>(extract<7:0>(v4798)) & 0x3f))
   t41 = (v4821 + v4774)
   t42 = (v4814 ^ v4792)
   t43 = (v4831 * v4781)
   t44 = (v4838 ^ v4770)
   t45 = (v4851 ^ v4849)
   t46 = (v4853 * v4849)
   t47 = (v4864 >> 0x3c)
   t48 = (v4873 >> 0x20)
   t49 = (v4875 >> (zext<64>(extract<7:0>(v4866)) & 0x3f))
   t50 = (v4889 ^ v4842)
   t51 = (v4882 ^ v4860)
   t52 = (v4898 * v4849)
   t53 = (v4905 ^ v4770)
   t54 = (v4916 ^ v4909)
   t55 = (v4918 | v4891)
   t56 = concat(0x0, ((v4952 == 1) ? 0x1 : 0x0))
   t57 = (v4958 ^ v4956)
   t58 = (v4960 * v4956)
   t59 = (v4971 >> 0x3c)
   t60 = (v4980 >> 0x20)
   t61 = (v4982 >> (zext<64>(extract<7:0>(v4973)) & 0x3f))
   t62 = (v4989 ^ v4967)
   t63 = (v4996 * v4956)
   t64 = (v5003 ^ v4770)
   t65 = concat(0x0, ((v5029 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v5033)
   t67 = (v5034 * v4823)
   t68 = (v5049 ^ v5045)
   t69 = (v5051 * v5045)
   t70 = (v5062 >> 0x3c)
   t71 = (v5071 >> 0x20)
   t72 = (v5073 >> (zext<64>(extract<7:0>(v5064)) & 0x3f))
   t73 = (v5089 ^ v5087)
   t74 = (v5091 * v5087)
   t75 = (v5102 >> 0x3c)
   t76 = (v5111 >> 0x20)
   t77 = (v5113 >> (zext<64>(extract<7:0>(v5104)) & 0x3f))
   t78 = (v5080 ^ v5058)
   t79 = (v5127 * v5045)
   t80 = (v5120 ^ v5098)
   t81 = (v5138 * v5087)
   t82 = (v5169 - v5041)
   t83 = (v5179 + v5041)
   t84 = -(v5041)
   t85 = (v5171 + 0xb138a)
   t86 = (v5134 ^ v5145)
   t87 = concat(0x0, ((v5273 == 0) ? 0x1 : 0x0))
   t88 = concat(0x0, ((v5273 == 1) ? 0x1 : 0x0))
   t89 = (v5292 ^ v5290)
   t90 = (v5294 * v5290)
   t91 = (v5305 >> 0x3c)
   t92 = (v5314 >> 0x20)
   t93 = (v5316 >> (zext<64>(extract<7:0>(v5307)) & 0x3f))
   t94 = (v5323 ^ v5301)
   t95 = (v5330 * v5290)
   t96 = zext<?>(v5341)
   t97 = (v5337 ^ v5145)
   t98 = concat(0x0, ((v5378 == 0) ? 0x1 : 0x0))
   t99 = concat(0x0, ((v5378 == 1) ? 0x1 : 0x0))
  t100 = (v5397 ^ v5395)
  t101 = (v5399 * v5395)
  t102 = (v5410 >> 0x3c)
  t103 = (v5419 >> 0x20)
  t104 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
  t105 = (v5428 ^ v5406)
  t106 = (v5435 * v5395)
  t107 = (v5442 ^ v5145)
  t108 = concat(0x0, ((v5468 == 0) ? 0x1 : 0x0))
  t109 = concat(0x0, ((v5468 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v5487)
  t111 = zext<?>(v5495)
  t112 = (v5518 ^ v5516)
  t113 = (v5520 * v5516)
  t114 = (v5531 >> 0x3c)
  t115 = (v5540 >> 0x20)
  t116 = (v5542 >> (zext<64>(extract<7:0>(v5533)) & 0x3f))
  t117 = (v5549 ^ v5527)
  t118 = (v5556 * v5516)
  t119 = (v5563 ^ v5145)
  t120 = (v5676 - v5231)
  t121 = (v5686 + v5567)
  t122 = (v5688 + v5678)
  t123 = (v5696 * v5503)
  t124 = (v5678 - v5704)
  t125 = (v5718 + v5708)
  t126 = (v5738 - v5734)
  t127 = (v5801 + v5740)
  t128 = (v5708 + v6164)
  t129 = (v6182 - v5734)
  t130 = (v6190 - v5980)
  t131 = (v6206 + v6198)
  t132 = (v6216 + v5181)
  t133 = (v6218 + v5704)
  t134 = (v6226 + v5734)
  t135 = (v6234 + v5980)
  t136 = (v6252 + v6250)
  t137 = (v6412 * v6414)
  t138 = (v6414 - v6405)
  t139 = (v6465 | v6458)
  t140 = (v6467 * v6420)
  t141 = (v6502 + v6405)
  t142 = -(v6506)
  t143 = (v6416 - v6506)
  t144 = (v6528 - v6524)
  t145 = (v6524 + v6506)
  t146 = (v6586 - v6584)
  t147 = (v6458 | v6628)
  t148 = (v6653 * v6611)
  t149 = (v6664 | v5380)
  t150 = (v6673 | v6666)
  t151 = (v6695 * v6697)
  t152 = (v6449 | v6675)
  t153 = (v6703 * v6697)
  t154 = (v6716 * v6714)
  t155 = (v6718 + v6699)
  t156 = (v6791 * v6697)
  t157 = (v6741 & v6799)
  t158 = (v6607 >> 0x29)
  t159 = zext<?>(v6831)
  t160 = zext<?>(v6847)
  t161 = zext<?>(v6871)
  t162 = (v6710 * v6693)
  t163 = (v6872 << 0x29)
  t164 = (v6884 + v6892)
  t165 = (v6697 * v6714)
  t166 = (v6899 + v6880)
  t167 = (v6907 + v6880)
  t168 = (v6722 + v6929)
  t169 = (v6919 - v6929)
  t170 = (v7098 * v7100)
  t171 = (v7118 | v6628)
  t172 = (v7134 * v7127)
  t173 = (v7140 + v7136)
  t174 = (v7154 * v7127)
  t175 = (v7160 + v7156)
  t176 = (v7174 * v7127)
  t177 = (v7180 + v7176)
  t178 = (v7182 * v3830)
  t179 = zext<?>(v7196)
  t180 = zext<?>(v7201)
  t181 = zext<?>(v7211)
  t182 = zext<?>(v7214)
  t183 = zext<?>(v7222)
  t184 = zext<?>(v7231)
  t185 = zext<?>(v7240)
  t186 = zext<?>(v7248)
  t187 = zext<?>(v7257)
  t188 = zext<?>(v7260)
  t189 = zext<?>(v7269)
  t190 = (v7277 >> 0x16)
  t191 = zext<?>(v7286)
  t192 = zext<?>(v7289)
  t193 = (v7299 >> 0x15)
  t194 = zext<?>(v7308)
  t195 = concat(0x0, (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7341)
  t197 = zext<?>(v7352)
  t198 = zext<?>(v7361)
  t199 = (v7362 << 0x16)
  t200 = (v7270 | v7372)
  t201 = zext<?>(v7386)
  t202 = zext<?>(v7394)
  t203 = (v7402 >> 0x2c)
  t204 = (v7194 >> 0x2b)
  t205 = zext<?>(v7418)
  t206 = zext<?>(v7433)
  t207 = concat(0x0, ((v7439 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v7443)
  t209 = concat(0x0, (((~(v7460) & ~(v7464)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v7468)
  t211 = zext<?>(v7476)
  t212 = zext<?>(v7617)
  t213 = zext<?>(v7626)
  t214 = (v7379 & v7635)
  t215 = zext<?>(v7644)
  t216 = (v7645 << 0x2c)
  t217 = (v7637 - v7660)
  t218 = (v7662 + v7653)
  t219 = (v7684 * v7660)
  t220 = (v7686 - v7680)
  t221 = (v7690 * v7698)
  t222 = (v7680 + v7660)
  t223 = (v7704 + v7700)
  t224 = (v7700 + v7680)
  t225 = -(v7714)
  t226 = (v7724 - v7660)
  t227 = (v7740 * v7660)
  t228 = (v7746 * v7660)
  t229 = (v7742 - v7714)
  t230 = (v7748 - v7714)
  t231 = (v7706 + v7770)
  t232 = (v7782 - v7770)
  t233 = (v7760 - v7770)
  t234 = (v7774 + v7802)
  t235 = (v7792 - v7802)
  t236 = (v7870 + v5567)
  t237 = (v7878 * v7698)
  t238 = (v7849 + v7894)
  t239 = (v7886 - v7894)
  t240 = (v7914 - v7898)
  t241 = (v7906 - v7924)
  t242 = (v7936 + v7928)
  t243 = (v7924 + v7898)
  t244 = (v7954 + v7946)
  t245 = (v7999 - v7997)
  t246 = (v8001 - v7856)
  t247 = (v8017 + v8009)
  t248 = (v8027 + v7997)
  t249 = (v8037 + v8029)
  t250 = (v8039 + v8047)
  t251 = (v8118 * v7698)
  t252 = (v8112 - v8126)
  t253 = (v8138 + v8130)
  t254 = (v8130 - v8148)
  t255 = (v8160 + v8152)
  t256 = (v8152 - v8170)
  t257 = (v8184 + v8182)
  t258 = (v8198 + v8126)
  t259 = (v8206 + v8148)
  t260 = (v8214 + v8170)
  t261 = (v8238 + v8230)
  t262 = (v8240 + v7495)
  t263 = (v8422 * v8420)
  t264 = (v8428 >> 0x20)
  t265 = (v8437 >> 0x3c)
  t266 = (v8430 >> (zext<64>(extract<7:0>(v8439)) & 0x3f))
  t267 = (v8446 ^ v8424)
  t268 = (v8455 * v8420)
  t269 = (v8462 ^ v8416)
  t270 = (v8418 << 0x30)
  t271 = (v8473 | v8312)
  t272 = (v8487 * v8466)
  t273 = -(v8489)
  t274 = (v8505 * v8466)
  t275 = (v8511 ^ v8416)
  t276 = (v8513 ^ v8507)
  t277 = (v8527 * v8466)
  t278 = (v8533 - v8529)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2050)
  t287 = extract<55:48>(v2050)
  t288 = extract<47:40>(v2050)
  t289 = extract<39:32>(v2050)
  t290 = extract<31:24>(v2050)
  t291 = extract<23:16>(v2050)
  t292 = extract<15:8>(v2050)
  t293 = extract<63:56>(v2054)
  t294 = extract<55:48>(v2054)
  t295 = extract<47:40>(v2054)
  t296 = extract<39:32>(v2054)
  t297 = extract<31:24>(v2054)
  t298 = extract<23:16>(v2054)
  t299 = extract<15:8>(v2054)
  t300 = extract<63:56>(v2058)
  t301 = extract<55:48>(v2058)
  t302 = extract<47:40>(v2058)
  t303 = extract<39:32>(v2058)
  t304 = extract<31:24>(v2058)
  t305 = extract<23:16>(v2058)
  t306 = extract<15:8>(v2058)
  t307 = extract<63:56>(v2056)
  t308 = extract<55:48>(v2056)
  t309 = extract<47:40>(v2056)
  t310 = extract<39:32>(v2056)
  t311 = extract<31:24>(v2056)
  t312 = extract<23:16>(v2056)
  t313 = extract<15:8>(v2056)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2053)
  t322 = extract<55:48>(v2053)
  t323 = extract<47:40>(v2053)
  t324 = extract<39:32>(v2053)
  t325 = extract<31:24>(v2053)
  t326 = extract<23:16>(v2053)
  t327 = extract<15:8>(v2053)
  t328 = extract<63:56>(v2055)
  t329 = extract<55:48>(v2055)
  t330 = extract<47:40>(v2055)
  t331 = extract<39:32>(v2055)
  t332 = extract<31:24>(v2055)
  t333 = extract<23:16>(v2055)
  t334 = extract<15:8>(v2055)
  t335 = extract<63:56>(v2057)
  t336 = extract<55:48>(v2057)
  t337 = extract<47:40>(v2057)
  t338 = extract<39:32>(v2057)
  t339 = extract<31:24>(v2057)
  t340 = extract<23:16>(v2057)
  t341 = extract<15:8>(v2057)
  t342 = extract<63:56>(v2403)
  t343 = extract<55:48>(v2403)
  t344 = extract<47:40>(v2403)
  t345 = extract<39:32>(v2403)
  t346 = extract<31:24>(v2403)
  t347 = extract<23:16>(v2403)
  t348 = extract<15:8>(v2403)
  t349 = extract<63:56>(v2059)
  t350 = extract<55:48>(v2059)
  t351 = extract<47:40>(v2059)
  t352 = extract<39:32>(v2059)
  t353 = extract<31:24>(v2059)
  t354 = extract<23:16>(v2059)
  t355 = extract<15:8>(v2059)
  t356 = extract<63:56>(v2049)
  t357 = extract<55:48>(v2049)
  t358 = extract<47:40>(v2049)
  t359 = extract<39:32>(v2049)
  t360 = extract<31:24>(v2049)
  t361 = extract<23:16>(v2049)
  t362 = extract<15:8>(v2049)
  t363 = extract<63:56>(v3293)
  t364 = extract<55:48>(v3293)
  t365 = extract<47:40>(v3293)
  t366 = extract<39:32>(v3293)
  t367 = extract<31:24>(v3293)
  t368 = extract<23:16>(v3293)
  t369 = extract<15:8>(v3293)
  t370 = extract<63:56>(v3306)
  t371 = extract<55:48>(v3306)
  t372 = extract<47:40>(v3306)
  t373 = extract<39:32>(v3306)
  t374 = extract<31:24>(v3306)
  t375 = extract<23:16>(v3306)
  t376 = extract<15:8>(v3306)
  t377 = extract<63:56>(v3739)
  t378 = extract<55:48>(v3739)
  t379 = extract<47:40>(v3739)
  t380 = extract<39:32>(v3739)
  t381 = extract<31:24>(v3739)
  t382 = extract<23:16>(v3739)
  t383 = extract<15:8>(v3739)
  t384 = extract<63:56>(v3752)
  t385 = extract<55:48>(v3752)
  t386 = extract<47:40>(v3752)
  t387 = extract<39:32>(v3752)
  t388 = extract<31:24>(v3752)
  t389 = extract<23:16>(v3752)
  t390 = extract<15:8>(v3752)
  t391 = extract<63:56>(v3765)
  t392 = extract<55:48>(v3765)
  t393 = extract<47:40>(v3765)
  t394 = extract<39:32>(v3765)
  t395 = extract<31:24>(v3765)
  t396 = extract<23:16>(v3765)
  t397 = extract<15:8>(v3765)
  t398 = extract<63:56>(v3778)
  t399 = extract<55:48>(v3778)
  t400 = extract<47:40>(v3778)
  t401 = extract<39:32>(v3778)
  t402 = extract<31:24>(v3778)
  t403 = extract<23:16>(v3778)
  t404 = extract<15:8>(v3778)
  t405 = extract<63:56>(v3791)
  t406 = extract<55:48>(v3791)
  t407 = extract<47:40>(v3791)
  t408 = extract<39:32>(v3791)
  t409 = extract<31:24>(v3791)
  t410 = extract<23:16>(v3791)
  t411 = extract<15:8>(v3791)
  t412 = extract<63:56>(v3830)
  t413 = extract<55:48>(v3830)
  t414 = extract<47:40>(v3830)
  t415 = extract<39:32>(v3830)
  t416 = extract<31:24>(v3830)
  t417 = extract<23:16>(v3830)
  t418 = extract<15:8>(v3830)
  t419 = extract<63:56>(v3843)
  t420 = extract<55:48>(v3843)
  t421 = extract<47:40>(v3843)
  t422 = extract<39:32>(v3843)
  t423 = extract<31:24>(v3843)
  t424 = extract<23:16>(v3843)
  t425 = extract<15:8>(v3843)
  t426 = extract<31:0>((0x8 + v2805))
  t427 = (v3867 & 0x3fffff)
  t428 = extract<63:56>(v2805)
  t429 = extract<55:48>(v2805)
  t430 = extract<47:40>(v2805)
  t431 = extract<39:32>(v2805)
  t432 = extract<31:24>(v2805)
  t433 = extract<23:16>(v2805)
  t434 = extract<15:8>(v2805)
  t435 = (v3872 - 0x8)
  t436 = (extract<31:0>(v3893) + extract<31:0>(v3915))
  t437 = (v3917 & 0x3fffff)
  t438 = (extract<31:0>(v3965) & extract<31:0>(v3915))
  t439 = (v3967 + extract<31:0>(v3944))
  t440 = extract<7:0>(v4032)
  t441 = (v5007 - v5014)
  t442 = (extract<31:0>(v5031) & extract<31:0>(v4954))
  t443 = extract<63:56>(v5181)
  t444 = extract<55:48>(v5181)
  t445 = extract<47:40>(v5181)
  t446 = extract<39:32>(v5181)
  t447 = extract<31:24>(v5181)
  t448 = extract<23:16>(v5181)
  t449 = extract<15:8>(v5181)
  t450 = extract<63:56>(v5200)
  t451 = extract<55:48>(v5200)
  t452 = extract<47:40>(v5200)
  t453 = extract<39:32>(v5200)
  t454 = extract<31:24>(v5200)
  t455 = extract<23:16>(v5200)
  t456 = extract<15:8>(v5200)
  t457 = extract<63:56>(v5227)
  t458 = extract<55:48>(v5227)
  t459 = extract<47:40>(v5227)
  t460 = extract<39:32>(v5227)
  t461 = extract<31:24>(v5227)
  t462 = extract<23:16>(v5227)
  t463 = extract<15:8>(v5227)
  t464 = (v5244 - v5251)
  t465 = (extract<31:0>(v5288) & 0x1)
  t466 = (v5349 - v5356)
  t467 = (v5446 - v5453)
  t468 = (extract<31:0>(v5485) & extract<31:0>(v5393))
  t469 = (v5487 & v5341)
  t470 = extract<63:56>(v5496)
  t471 = extract<55:48>(v5496)
  t472 = extract<47:40>(v5496)
  t473 = extract<39:32>(v5496)
  t474 = extract<31:24>(v5495)
  t475 = extract<23:16>(v5495)
  t476 = extract<15:8>(v5495)
  t477 = extract<63:56>(v5567)
  t478 = extract<55:48>(v5567)
  t479 = extract<47:40>(v5567)
  t480 = extract<39:32>(v5567)
  t481 = extract<31:24>(v5567)
  t482 = extract<23:16>(v5567)
  t483 = extract<15:8>(v5567)
  t484 = extract<63:56>(v6266)
  t485 = extract<55:48>(v6266)
  t486 = extract<47:40>(v6266)
  t487 = extract<39:32>(v6266)
  t488 = extract<31:24>(v6266)
  t489 = extract<23:16>(v6266)
  t490 = extract<15:8>(v6266)
  t491 = extract<63:56>(v6558)
  t492 = extract<55:48>(v6558)
  t493 = extract<47:40>(v6558)
  t494 = extract<39:32>(v6558)
  t495 = extract<31:24>(v6558)
  t496 = extract<23:16>(v6558)
  t497 = extract<15:8>(v6558)
  t498 = extract<63:56>(v6675)
  t499 = extract<55:48>(v6675)
  t500 = extract<47:40>(v6675)
  t501 = extract<39:32>(v6675)
  t502 = extract<31:24>(v6675)
  t503 = extract<23:16>(v6675)
  t504 = extract<15:8>(v6675)
  t505 = extract<63:56>(v6751)
  t506 = extract<55:48>(v6751)
  t507 = extract<47:40>(v6751)
  t508 = extract<39:32>(v6751)
  t509 = extract<31:24>(v6751)
  t510 = extract<23:16>(v6751)
  t511 = extract<15:8>(v6751)
  t512 = extract<63:56>(v6772)
  t513 = extract<55:48>(v6772)
  t514 = extract<47:40>(v6772)
  t515 = extract<39:32>(v6772)
  t516 = extract<31:24>(v6772)
  t517 = extract<23:16>(v6772)
  t518 = extract<15:8>(v6772)
  t519 = extract<31:0>(v6815)
  t520 = (extract<31:0>(v6815) + zext<?>(v6841))
  t521 = (v6847 - (v6831 + zext<?>(v6865)))
  t522 = extract<63:56>(v6955)
  t523 = extract<55:48>(v6955)
  t524 = extract<47:40>(v6955)
  t525 = extract<39:32>(v6955)
  t526 = extract<31:24>(v6955)
  t527 = extract<23:16>(v6955)
  t528 = extract<15:8>(v6955)
  t529 = extract<31:0>(v7194)
  t530 = (v7196 & 0x3fffff)
  t531 = (v7211 & 0xa5fe4)
  t532 = (v7214 + v7214)
  t533 = (0xa5fe4 + extract<31:0>(v7194))
  t534 = (v7231 & 0x3fffff)
  t535 = -(v7222)
  t536 = extract<31:0>((v7194 + v7249))
  t537 = (v7257 + 0xa5fe4)
  t538 = (v7260 & 0x3fffff)
  t539 = extract<31:0>(v7279)
  t540 = (v7286 & 0x3fffff)
  t541 = (extract<31:0>(v7301) & 0x9fe46)
  t542 = (v7269 - v7240)
  t543 = (v7240 - v7201)
  t544 = ((extract<31:0>(v7279) + 0x24ff23) + zext<?>(v7335))
  t545 = (v7341 - v7308)
  t546 = (v7352 - extract<31:0>(v7331))
  t547 = (v7361 & 0x3fffff)
  t548 = (v7341 & 0x3fffff)
  t549 = (extract<31:0>(v7411) & 0xa3bef)
  t550 = (v7308 | extract<31:0>(v7331))
  t551 = (extract<31:0>(v7441) & extract<31:0>(v7331))
  t552 = (v7386 - v7394)
  t553 = (extract<31:0>(v7466) | v7443)
  t554 = (v7468 + v7418)
  t555 = (v7394 - v7289)
  t556 = extract<63:56>(v7495)
  t557 = extract<55:48>(v7495)
  t558 = extract<47:40>(v7495)
  t559 = extract<39:32>(v7495)
  t560 = extract<31:24>(v7495)
  t561 = extract<23:16>(v7495)
  t562 = extract<15:8>(v7495)
  t563 = extract<63:56>(v7508)
  t564 = extract<55:48>(v7508)
  t565 = extract<47:40>(v7508)
  t566 = extract<39:32>(v7508)
  t567 = extract<31:24>(v7508)
  t568 = extract<23:16>(v7508)
  t569 = extract<15:8>(v7508)
  t570 = extract<63:56>(v7521)
  t571 = extract<55:48>(v7521)
  t572 = extract<47:40>(v7521)
  t573 = extract<39:32>(v7521)
  t574 = extract<31:24>(v7521)
  t575 = extract<23:16>(v7521)
  t576 = extract<15:8>(v7521)
  t577 = extract<63:56>(v7534)
  t578 = extract<55:48>(v7534)
  t579 = extract<47:40>(v7534)
  t580 = extract<39:32>(v7534)
  t581 = extract<31:24>(v7534)
  t582 = extract<23:16>(v7534)
  t583 = extract<15:8>(v7534)
  t584 = extract<63:56>(v7547)
  t585 = extract<55:48>(v7547)
  t586 = extract<47:40>(v7547)
  t587 = extract<39:32>(v7547)
  t588 = extract<31:24>(v7547)
  t589 = extract<23:16>(v7547)
  t590 = extract<15:8>(v7547)
  t591 = extract<63:56>(v7110)
  t592 = extract<55:48>(v7110)
  t593 = extract<47:40>(v7110)
  t594 = extract<39:32>(v7110)
  t595 = extract<31:24>(v7110)
  t596 = extract<23:16>(v7110)
  t597 = extract<15:8>(v7110)
  t598 = extract<63:56>(v7190)
  t599 = extract<55:48>(v7190)
  t600 = extract<47:40>(v7190)
  t601 = extract<39:32>(v7190)
  t602 = extract<31:24>(v7190)
  t603 = extract<23:16>(v7190)
  t604 = extract<15:8>(v7190)
  t605 = (extract<31:0>(v7404) + zext<?>(v7487))
  t606 = (v7617 - v7476)
  t607 = (v7626 + 0xd1df7)
  t608 = extract<63:56>(v7828)
  t609 = extract<55:48>(v7828)
  t610 = extract<47:40>(v7828)
  t611 = extract<39:32>(v7828)
  t612 = extract<31:24>(v7828)
  t613 = extract<23:16>(v7828)
  t614 = extract<15:8>(v7828)
  t615 = extract<63:56>(v7968)
  t616 = extract<55:48>(v7968)
  t617 = extract<47:40>(v7968)
  t618 = extract<39:32>(v7968)
  t619 = extract<31:24>(v7968)
  t620 = extract<23:16>(v7968)
  t621 = extract<15:8>(v7968)
  t622 = extract<63:56>(v8051)
  t623 = extract<55:48>(v8051)
  t624 = extract<47:40>(v8051)
  t625 = extract<39:32>(v8051)
  t626 = extract<31:24>(v8051)
  t627 = extract<23:16>(v8051)
  t628 = extract<15:8>(v8051)
  t629 = extract<63:56>(v8294)
  t630 = extract<55:48>(v8294)
  t631 = extract<47:40>(v8294)
  t632 = extract<39:32>(v8294)
  t633 = extract<31:24>(v8294)
  t634 = extract<23:16>(v8294)
  t635 = extract<15:8>(v8294)
  t636 = extract<63:56>(v8302)
  t637 = extract<55:48>(v8302)
  t638 = extract<47:40>(v8302)
  t639 = extract<39:32>(v8302)
  t640 = extract<31:24>(v8302)
  t641 = extract<23:16>(v8302)
  t642 = extract<15:8>(v8302)
  t643 = extract<63:56>(v8334)
  t644 = extract<55:48>(v8334)
  t645 = extract<47:40>(v8334)
  t646 = extract<39:32>(v8334)
  t647 = extract<31:24>(v8334)
  t648 = extract<23:16>(v8334)
  t649 = extract<15:8>(v8334)
  t650 = extract<63:56>(v8332)
  t651 = extract<55:48>(v8332)
  t652 = extract<47:40>(v8332)
  t653 = extract<39:32>(v8332)
  t654 = extract<31:24>(v8332)
  t655 = extract<23:16>(v8332)
  t656 = extract<15:8>(v8332)
  t657 = extract<7:0>(v8480)
  t658 = (0x2 * extract<7:0>(v8480))
  t659 = (0x3 * extract<7:0>(v8480))
  t660 = (0x4 * extract<7:0>(v8480))
  t661 = (0x5 * extract<7:0>(v8480))
  t662 = (0x6 * extract<7:0>(v8480))
  t663 = (0x7 * extract<7:0>(v8480))
  t664 = (0x8 * extract<7:0>(v8480))
  t665 = (0x9 * extract<7:0>(v8480))
  t666 = (0xa * extract<7:0>(v8480))
  t667 = (0xb * extract<7:0>(v8480))
  t668 = (0xc * extract<7:0>(v8480))
  t669 = (0xd * extract<7:0>(v8480))
  t670 = (0xe * extract<7:0>(v8480))
  t671 = (0xf * extract<7:0>(v8480))
  t672 = (0x10 * extract<7:0>(v8480))
  t673 = (0x11 * extract<7:0>(v8480))
  t674 = (0x12 * extract<7:0>(v8480))
  t675 = (0x13 * extract<7:0>(v8480))
  t676 = (0x14 * extract<7:0>(v8480))
  t677 = (0x15 * extract<7:0>(v8480))
  t678 = (0x16 * extract<7:0>(v8480))
  t679 = (0x17 * extract<7:0>(v8480))
  t680 = (0x18 * extract<7:0>(v8480))
  t681 = (0x19 * extract<7:0>(v8480))
  t682 = (0x1a * extract<7:0>(v8480))
  t683 = (0x1b * extract<7:0>(v8480))
  t684 = (0x1c * extract<7:0>(v8480))
  t685 = (0x1d * extract<7:0>(v8480))
  t686 = (0x1e * extract<7:0>(v8480))
  t687 = (0x1f * extract<7:0>(v8480))
  t688 = (0x20 * extract<7:0>(v8480))
  t689 = (0x21 * extract<7:0>(v8480))
  t690 = (0x22 * extract<7:0>(v8480))
  t691 = (0x23 * extract<7:0>(v8480))
  t692 = (0x24 * extract<7:0>(v8480))
  t693 = (0x25 * extract<7:0>(v8480))
  t694 = (0x26 * extract<7:0>(v8480))
  t695 = (0x27 * extract<7:0>(v8480))
  t696 = (0x28 * extract<7:0>(v8480))
  t697 = (0x29 * extract<7:0>(v8480))
  t698 = (0x2a * extract<7:0>(v8480))
  t699 = (0x2b * extract<7:0>(v8480))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401e321b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410c36ac: mov rbp, rsp
    rbp = v2770;

    // 0x1410c36b6: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1410c36c2: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1410c36ca: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1410c3705: mov r10, r9
    r10 = v2805;

    // 0x1410c3708: sub r10, rsi
    r10 = t1;

    // 0x1410c370b: imul r10, rcx
    r10 = v2873;

    // 0x1410c3737: mov r8, rcx
    r8 = v2932;

    // 0x1410c374b: mov rcx, rdx
    rcx = v2792;

    // 0x1410c3758: sub rax, r10
    rax = t2;

    // 0x1410c3765: add r11, rax
    r11 = t3;

    // 0x1410c3768: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1410c3770: mov rsi, rdi
    rsi = v3003;

    // 0x1410c3781: mov rax, rsi
    rax = v3007;

    // 0x1410c3787: mov rcx, rax
    rcx = v3018;

    // 0x1410c37b9: imul r11, r8
    r11 = v2995;

    // 0x1410c37bd: add rax, rcx
    rax = v3023;

    // 0x1410c37cc: add rcx, rax
    rcx = v3109;

    // 0x1410c37dc: add rsi, rsi
    rsi = v3121;

    // 0x1410c37df: mov rbx, rcx
    rbx = v3111;

    // 0x1410c37e2: sub rcx, rsi
    rcx = v3111;

    // 0x1410c37e8: mov rsi, rax
    rsi = v3093;

    // 0x1410c37f1: mov rdx, rax
    rdx = v3093;

    // 0x1410c3815: mov rax, rcx
    rax = v3138;

    // 0x1410c3827: mov r8, rsi
    r8 = v3250;

    // 0x1410c384b: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1410c385a: sub rdi, r8
    rdi = t4;

    // 0x1410c386b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1410c387b: mov rdx, rax
    rdx = v3349;

    // 0x1410c38a1: mov rbx, rax
    rbx = v3407;

    // 0x1410c38ab: mov rcx, rbx
    rcx = v3425;

    // 0x1410c38b2: mov rdx, rbx
    rdx = v3425;

    // 0x1410c38cd: mov r14, rax
    r14 = v3407;

    // 0x1410c38d7: mov rcx, r14
    rcx = v3476;

    // 0x1410c38de: mov rsi, r14
    rsi = v3476;

    // 0x1410c38fc: mov r14, rax
    r14 = v3407;

    // 0x1410c3906: mov rcx, r14
    rcx = v3534;

    // 0x1410c390d: mov r15, r14
    r15 = v3534;

    // 0x1410c3914: shr r15, cl
    r15 = v3549;

    // 0x1410c3955: mov rcx, rax
    rcx = v3624;

    // 0x1410c395c: mov r14, rax
    r14 = v3624;

    // 0x1410c3995: lea rax, [r10 + rbx]
    rax = t5;

    // 0x1410c3999: or rcx, qword ptr [rbp - 0x38]
    rcx = v2902;

    // 0x1410c39a1: add rcx, r8
    rcx = v3267;

    // 0x1410c39a4: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1410c39af: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1410c39b8: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1410c39c1: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1410c39cd: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1410c39dc: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1410c3a06: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1410c3a15: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1410c3a28: lea eax, [r9 + 8]
    rax = t6;

    // 0x1410c3a31: and eax, ecx
    rax = t7;

    // 0x1410c3a33: mov rcx, r9
    rcx = v2805;

    // 0x1410c3a3a: shr rcx, 0x16
    rcx = t8;

    // 0x1410c3a43: setb dl
    rdx = t9;

    // 0x1410c3a46: add ecx, edx
    rcx = t10;

    // 0x1410c3a48: mov rsi, rcx
    rsi = v3918;

    // 0x1410c3a4b: shl rsi, 0x16
    rsi = t11;

    // 0x1410c3a4f: or rax, rsi
    rax = t12;

    // 0x1410c3a52: mov rsi, r9
    rsi = v2805;

    // 0x1410c3a55: shr rsi, 0x2c
    rsi = t13;

    // 0x1410c3a62: sete r10b
    r10 = t14;

    // 0x1410c3a66: and r10d, edx
    r10 = t15;

    // 0x1410c3a69: add r10d, esi
    r10 = t16;

    // 0x1410c3a6c: shl r10, 0x2c
    r10 = t17;

    // 0x1410c3a7a: and rax, rcx
    rax = t18;

    // 0x1410c3a7d: or rax, r10
    rax = t19;

    // 0x1410c3a80: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2826;

    // 0x1410c3a84: mov rdi, qword ptr [rbp - 8]
    rdi = v2932;

    // 0x1410c3a88: or rcx, rdi
    rcx = v4009;

    // 0x1410c3a8b: mov rdx, rbx
    rdx = v3703;

    // 0x1410c3a8e: sub rdx, rax
    rdx = t20;

    // 0x1410c3a91: imul rdx, rcx
    rdx = v4020;

    // 0x1410c3a95: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3293;

    // 0x1410c3aac: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3336;

    // 0x1410c3aed: mov rax, qword ptr [rbp - 0x10]
    rax = v2792;

    // 0x1410c3b0c: mov r15, qword ptr [rbp - 0x28]
    r15 = v3003;

    // 0x1410c3b10: mov r14, r15
    r14 = v4141;

    // 0x1410c3b13: xor r14, rbx
    r14 = v4139;

    // 0x1410c3b1a: mov rcx, r14
    rcx = v4152;

    // 0x1410c3b21: mov rax, r14
    rax = v4152;

    // 0x1410c3b28: shr rax, cl
    rax = v4167;

    // 0x1410c3b49: mov r14, r15
    r14 = v4141;

    // 0x1410c3b4c: xor r14, rbx
    r14 = v4202;

    // 0x1410c3b53: mov rcx, r14
    rcx = v4213;

    // 0x1410c3b5a: mov r11, r14
    r11 = v4213;

    // 0x1410c3b78: mov r14, r15
    r14 = v4141;

    // 0x1410c3b7b: mov r9, r15
    r9 = v4141;

    // 0x1410c3b7e: xor r14, rbx
    r14 = v4260;

    // 0x1410c3b85: mov rcx, r14
    rcx = v4273;

    // 0x1410c3b8c: mov r15, r14
    r15 = v4273;

    // 0x1410c3bba: imul rdx, rdi
    rdx = v4067;

    // 0x1410c3bbe: imul rsi, rdi
    rsi = v4094;

    // 0x1410c3bc4: or r11, rcx
    r11 = v4304;

    // 0x1410c3bd4: mov r14, r9
    r14 = v4264;

    // 0x1410c3bd7: xor r14, r11
    r14 = v4362;

    // 0x1410c3bde: mov rcx, r14
    rcx = v4373;

    // 0x1410c3be5: mov r15, r14
    r15 = v4373;

    // 0x1410c3c10: mov rdi, rcx
    rdi = v4434;

    // 0x1410c3c17: mov r9, qword ptr [rbp - 0x20]
    r9 = v2958;

    // 0x1410c3c2b: imul r8, rdi
    r8 = v4183;

    // 0x1410c3c5f: mov r9, qword ptr [rbp - 0x18]
    r9 = v2856;

    // 0x1410c3c63: imul rcx, r9
    rcx = v4478;

    // 0x1410c3c7e: mov r15, rcx
    r15 = v4566;

    // 0x1410c3cc0: mov r10, rdx
    r10 = v4633;

    // 0x1410c3ccd: mov r11, qword ptr [rbp - 0x30]
    r11 = v3752;

    // 0x1410c3cd1: mov r8, r11
    r8 = v4645;

    // 0x1410c3cd4: xor r8, rdx
    r8 = t21;

    // 0x1410c3cd7: imul r8, rdx
    r8 = t22;

    // 0x1410c3cdb: mov rcx, r8
    rcx = v4656;

    // 0x1410c3cde: shr rcx, 0x3c
    rcx = t23;

    // 0x1410c3ce2: mov rdi, r8
    rdi = v4656;

    // 0x1410c3ce5: shr rdi, 0x20
    rdi = t24;

    // 0x1410c3ce9: shr rdi, cl
    rdi = t25;

    // 0x1410c3cec: mov r14, qword ptr [rbp - 8]
    r14 = v2932;

    // 0x1410c3cf0: imul rsi, r14
    rsi = v4615;

    // 0x1410c3cfb: xor rdi, r8
    rdi = t26;

    // 0x1410c3cfe: imul rdi, rdx
    rdi = t27;

    // 0x1410c3d0c: mov r8, r11
    r8 = v4645;

    // 0x1410c3d0f: mov r10, r11
    r10 = v4645;

    // 0x1410c3d12: xor r8, rsi
    r8 = t28;

    // 0x1410c3d15: imul r8, rsi
    r8 = t29;

    // 0x1410c3d19: mov rcx, r8
    rcx = v4734;

    // 0x1410c3d1c: shr rcx, 0x3c
    rcx = t30;

    // 0x1410c3d20: mov rdx, r8
    rdx = v4734;

    // 0x1410c3d23: shr rdx, 0x20
    rdx = t31;

    // 0x1410c3d27: shr rdx, cl
    rdx = t32;

    // 0x1410c3d2a: xor rdx, r8
    rdx = t33;

    // 0x1410c3d2d: imul rdx, rsi
    rdx = t34;

    // 0x1410c3d31: xor rdi, rdx
    rdi = t35;

    // 0x1410c3d3e: mov rbx, r10
    rbx = v4725;

    // 0x1410c3d41: xor rbx, r11
    rbx = t36;

    // 0x1410c3d44: imul rbx, r11
    rbx = t37;

    // 0x1410c3d48: mov rcx, rbx
    rcx = v4792;

    // 0x1410c3d4b: shr rcx, 0x3c
    rcx = t38;

    // 0x1410c3d4f: mov r8, rbx
    r8 = v4792;

    // 0x1410c3d52: shr r8, 0x20
    r8 = t39;

    // 0x1410c3d56: shr r8, cl
    r8 = t40;

    // 0x1410c3d63: add rsi, rdi
    rsi = t41;

    // 0x1410c3d66: xor r8, rbx
    r8 = t42;

    // 0x1410c3d69: imul r8, r11
    r8 = t43;

    // 0x1410c3d6d: xor r8, rdx
    r8 = t44;

    // 0x1410c3d7a: mov r11, r10
    r11 = v4725;

    // 0x1410c3d7d: xor r11, rdi
    r11 = t45;

    // 0x1410c3d80: imul r11, rdi
    r11 = t46;

    // 0x1410c3d84: mov rcx, r11
    rcx = v4860;

    // 0x1410c3d87: shr rcx, 0x3c
    rcx = t47;

    // 0x1410c3d8b: mov rbx, r11
    rbx = v4860;

    // 0x1410c3d8e: shr rbx, 0x20
    rbx = t48;

    // 0x1410c3d92: shr rbx, cl
    rbx = t49;

    // 0x1410c3d9f: xor rcx, r8
    rcx = t50;

    // 0x1410c3da2: xor rbx, r11
    rbx = t51;

    // 0x1410c3da5: imul rbx, rdi
    rbx = t52;

    // 0x1410c3da9: xor rbx, rdx
    rbx = t53;

    // 0x1410c3db6: xor r8, rbx
    r8 = t54;

    // 0x1410c3db9: imul r15, r14
    r15 = v4574;

    // 0x1410c3dc6: or r8, rcx
    r8 = t55;

    // 0x1410c3dc9: sete dil
    rdi = t56;

    // 0x1410c3dd7: mov r11, r10
    r11 = v4725;

    // 0x1410c3dda: xor r11, r8
    r11 = t57;

    // 0x1410c3ddd: imul r11, r8
    r11 = t58;

    // 0x1410c3de1: mov rcx, r11
    rcx = v4967;

    // 0x1410c3de4: shr rcx, 0x3c
    rcx = t59;

    // 0x1410c3de8: mov rbx, r11
    rbx = v4967;

    // 0x1410c3deb: shr rbx, 0x20
    rbx = t60;

    // 0x1410c3def: shr rbx, cl
    rbx = t61;

    // 0x1410c3df2: xor rbx, r11
    rbx = t62;

    // 0x1410c3df5: imul rbx, r8
    rbx = t63;

    // 0x1410c3df9: xor rbx, rdx
    rbx = t64;

    // 0x1410c3e0c: sete r14b
    r14 = t65;

    // 0x1410c3e10: and r14d, edi
    r14 = t66;

    // 0x1410c3e13: imul r14, rsi
    r14 = t67;

    // 0x1410c3e21: mov r10, qword ptr [rbp - 0x58]
    r10 = v2805;

    // 0x1410c3e25: mov rdi, r10
    rdi = v5047;

    // 0x1410c3e28: xor rdi, rsi
    rdi = t68;

    // 0x1410c3e2b: imul rdi, rsi
    rdi = t69;

    // 0x1410c3e2f: mov rcx, rdi
    rcx = v5058;

    // 0x1410c3e32: shr rcx, 0x3c
    rcx = t70;

    // 0x1410c3e36: mov r8, rdi
    r8 = v5058;

    // 0x1410c3e39: shr r8, 0x20
    r8 = t71;

    // 0x1410c3e3d: shr r8, cl
    r8 = t72;

    // 0x1410c3e4a: mov rbx, r10
    rbx = v5047;

    // 0x1410c3e4d: xor rbx, r11
    rbx = t73;

    // 0x1410c3e50: imul rbx, r11
    rbx = t74;

    // 0x1410c3e54: mov rcx, rbx
    rcx = v5098;

    // 0x1410c3e57: shr rcx, 0x3c
    rcx = t75;

    // 0x1410c3e5b: mov rdx, rbx
    rdx = v5098;

    // 0x1410c3e5e: shr rdx, 0x20
    rdx = t76;

    // 0x1410c3e62: shr rdx, cl
    rdx = t77;

    // 0x1410c3e65: xor r8, rdi
    r8 = t78;

    // 0x1410c3e68: imul r8, rsi
    r8 = t79;

    // 0x1410c3e6c: xor rdx, rbx
    rdx = t80;

    // 0x1410c3e6f: imul rdx, r11
    rdx = t81;

    // 0x1410c3e8a: sub rsi, r14
    rsi = t82;

    // 0x1410c3e8d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3726;

    // 0x1410c3e94: add rcx, r14
    rcx = t83;

    // 0x1410c3e9e: neg r14
    r14 = t84;

    // 0x1410c3ea8: add rsi, 0xb138a
    rsi = t85;

    // 0x1410c3eaf: imul rsi, rdi
    rsi = v5219;

    // 0x1410c3eb3: mov r13, rsi
    r13 = v5227;

    // 0x1410c3ebd: xor r8, rdx
    r8 = t86;

    // 0x1410c3ed1: setne sil
    rsi = t87;

    // 0x1410c3edc: sete dil
    rdi = t88;

    // 0x1410c3eea: mov r11, r10
    r11 = v5047;

    // 0x1410c3eed: xor r11, r8
    r11 = t89;

    // 0x1410c3ef0: imul r11, r8
    r11 = t90;

    // 0x1410c3ef4: mov rcx, r11
    rcx = v5301;

    // 0x1410c3ef7: shr rcx, 0x3c
    rcx = t91;

    // 0x1410c3efb: mov rbx, r11
    rbx = v5301;

    // 0x1410c3efe: shr rbx, 0x20
    rbx = t92;

    // 0x1410c3f02: shr rbx, cl
    rbx = t93;

    // 0x1410c3f05: xor rbx, r11
    rbx = t94;

    // 0x1410c3f08: imul rbx, r8
    rbx = t95;

    // 0x1410c3f0c: and edi, r9d
    rdi = t96;

    // 0x1410c3f0f: xor rbx, rdx
    rbx = t97;

    // 0x1410c3f24: setne sil
    rsi = t98;

    // 0x1410c3f2f: sete r8b
    r8 = t99;

    // 0x1410c3f3d: mov rbx, r10
    rbx = v5047;

    // 0x1410c3f40: xor rbx, r11
    rbx = t100;

    // 0x1410c3f43: imul rbx, r11
    rbx = t101;

    // 0x1410c3f47: mov rcx, rbx
    rcx = v5406;

    // 0x1410c3f4a: shr rcx, 0x3c
    rcx = t102;

    // 0x1410c3f4e: mov r15, rbx
    r15 = v5406;

    // 0x1410c3f51: shr r15, 0x20
    r15 = t103;

    // 0x1410c3f55: shr r15, cl
    r15 = t104;

    // 0x1410c3f58: xor r15, rbx
    r15 = t105;

    // 0x1410c3f5b: imul r15, r11
    r15 = t106;

    // 0x1410c3f5f: xor r15, rdx
    r15 = t107;

    // 0x1410c3f71: setne sil
    rsi = t108;

    // 0x1410c3f7e: sete cl
    rcx = t109;

    // 0x1410c3f81: and ecx, r8d
    rcx = t110;

    // 0x1410c3f84: and ecx, edi
    rcx = t111;

    // 0x1410c3f86: mov rsi, rcx
    rsi = v5496;

    // 0x1410c3f97: mov r8, r10
    r8 = v5047;

    // 0x1410c3f9a: xor r8, rdi
    r8 = t112;

    // 0x1410c3f9d: imul r8, rdi
    r8 = t113;

    // 0x1410c3fa1: mov rcx, r8
    rcx = v5527;

    // 0x1410c3fa4: shr rcx, 0x3c
    rcx = t114;

    // 0x1410c3fa8: mov r11, r8
    r11 = v5527;

    // 0x1410c3fab: shr r11, 0x20
    r11 = t115;

    // 0x1410c3faf: shr r11, cl
    r11 = t116;

    // 0x1410c3fb2: xor r11, r8
    r11 = t117;

    // 0x1410c3fb5: imul r11, rdi
    r11 = t118;

    // 0x1410c3fb9: xor r11, rdx
    r11 = t119;

    // 0x1410c3fc3: mov r8, qword ptr [rbp - 0x10]
    r8 = v4434;

    // 0x1410c3fd8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3003;

    // 0x1410c3fdc: xor rdi, rdx
    rdi = v5605;

    // 0x1410c3fe3: mov rcx, rdi
    rcx = v5616;

    // 0x1410c3fea: mov r9, rdi
    r9 = v5616;

    // 0x1410c3ffe: mov rax, r9
    rax = v5656;

    // 0x1410c4005: mov r9, r14
    r9 = v5200;

    // 0x1410c4008: sub r9, r13
    r9 = t120;

    // 0x1410c4015: add rdi, r11
    rdi = t121;

    // 0x1410c4018: add rdi, r9
    rdi = t122;

    // 0x1410c401b: imul rdi, rsi
    rdi = t123;

    // 0x1410c401f: sub r9, rdi
    r9 = t124;

    // 0x1410c402f: add rsi, r9
    rsi = t125;

    // 0x1410c4032: imul rsi, r8
    rsi = v5726;

    // 0x1410c4036: mov r11, r9
    r11 = v5708;

    // 0x1410c4039: sub r11, rsi
    r11 = t126;

    // 0x1410c404d: mov r10, qword ptr [rbp - 0x88]
    r10 = v4518;

    // 0x1410c4054: mov r12, r10
    r12 = v5761;

    // 0x1410c4057: xor r12, r15
    r12 = v5748;

    // 0x1410c405e: mov rcx, r12
    rcx = v5772;

    // 0x1410c4065: mov rax, r12
    rax = v5772;

    // 0x1410c4079: add r8, r11
    r8 = t127;

    // 0x1410c408d: mov r12, r10
    r12 = v5761;

    // 0x1410c4090: xor r12, r15
    r12 = v5822;

    // 0x1410c4097: mov rcx, r12
    rcx = v5833;

    // 0x1410c409e: mov r11, r12
    r11 = v5833;

    // 0x1410c40bc: mov r12, r10
    r12 = v5761;

    // 0x1410c40bf: xor r12, r15
    r12 = v5880;

    // 0x1410c40c6: mov rcx, r12
    rcx = v5891;

    // 0x1410c40cd: mov r13, r12
    r13 = v5891;

    // 0x1410c40fb: mov rdx, qword ptr [rbp - 8]
    rdx = v2932;

    // 0x1410c410e: imul r8, rbx
    r8 = v5803;

    // 0x1410c4123: mov rbx, r10
    rbx = v5761;

    // 0x1410c4126: mov r12, r10
    r12 = v5761;

    // 0x1410c4129: xor r12, r15
    r12 = v5993;

    // 0x1410c4130: mov rcx, r12
    rcx = v6006;

    // 0x1410c4137: mov r13, r12
    r13 = v6006;

    // 0x1410c4141: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4537;

    // 0x1410c4145: mov r10, qword ptr [rbp - 0x48]
    r10 = v4691;

    // 0x1410c4149: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4925;

    // 0x1410c417f: mov r14, r10
    r14 = v6093;

    // 0x1410c4190: mov r11, rbx
    r11 = v5995;

    // 0x1410c4193: xor r11, r10
    r11 = v6113;

    // 0x1410c419a: mov rcx, r11
    rcx = v6124;

    // 0x1410c41a1: mov rbx, r11
    rbx = v6124;

    // 0x1410c41b9: add r9, rbx
    r9 = t128;

    // 0x1410c41bc: sub r9, rsi
    r9 = t129;

    // 0x1410c41bf: sub r9, r8
    r9 = t130;

    // 0x1410c41cc: add rax, r9
    rax = t131;

    // 0x1410c41cf: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5227;

    // 0x1410c41d6: add rcx, qword ptr [rbp - 0x98]
    rcx = t132;

    // 0x1410c41dd: add rcx, rdi
    rcx = t133;

    // 0x1410c41e0: add rcx, rsi
    rcx = t134;

    // 0x1410c41e3: add rcx, r8
    rcx = t135;

    // 0x1410c41e6: mov rdx, rcx
    rdx = v6242;

    // 0x1410c41f3: add rcx, rdx
    rcx = t136;

    // 0x1410c41fa: add rcx, rax
    rcx = v6254;

    // 0x1410c4201: mov r13, qword ptr [rbp - 0x28]
    r13 = v3003;

    // 0x1410c4218: mov rcx, r13
    rcx = v6285;

    // 0x1410c422e: or rdi, rcx
    rdi = v6300;

    // 0x1410c4233: mov rcx, r13
    rcx = v6285;

    // 0x1410c4250: or rdi, rcx
    rdi = v6398;

    // 0x1410c425d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3739;

    // 0x1410c4261: imul rax, rdx
    rax = t137;

    // 0x1410c4265: sub rdx, rdi
    rdx = t138;

    // 0x1410c4268: mov r9, qword ptr [rbp - 0x70]
    r9 = v2807;

    // 0x1410c4279: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5587;

    // 0x1410c427d: mov rbx, rsi
    rbx = v6443;

    // 0x1410c4280: mov r15, qword ptr [rbp - 0x40]
    r15 = v2826;

    // 0x1410c4284: or rbx, r15
    rbx = v6445;

    // 0x1410c4287: mov r12, r11
    r12 = v6436;

    // 0x1410c428a: or r12, qword ptr [rbp - 0x68]
    r12 = v5496;

    // 0x1410c428e: mov r8, rbx
    r8 = v6449;

    // 0x1410c4291: or r8, r12
    r8 = t139;

    // 0x1410c429d: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4505;

    // 0x1410c42a4: mov r9, r10
    r9 = v6491;

    // 0x1410c42aa: imul r8, rdx
    r8 = t140;

    // 0x1410c42ae: add r8, rdi
    r8 = t141;

    // 0x1410c42b1: sub r9, r8
    r9 = t142;

    // 0x1410c42b4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5967;

    // 0x1410c42b8: imul r9, rdi
    r9 = v6514;

    // 0x1410c42bc: sub rax, r8
    rax = t143;

    // 0x1410c42bf: sub rax, r9
    rax = t144;

    // 0x1410c42c2: add r9, r8
    r9 = t145;

    // 0x1410c42c5: mov rdx, qword ptr [rbp - 8]
    rdx = v6093;

    // 0x1410c42cd: add r9, rax
    r9 = v6544;

    // 0x1410c42d4: or r11, qword ptr [rbp - 0x38]
    r11 = v2902;

    // 0x1410c42d8: mov r13, qword ptr [rbp - 0x90]
    r13 = v3830;

    // 0x1410c42df: mov rax, qword ptr [rbp - 0x30]
    rax = v3752;

    // 0x1410c42e3: sub rax, r13
    rax = t146;

    // 0x1410c42e6: or r11, rdx
    r11 = v6552;

    // 0x1410c42ed: mov r9, qword ptr [rbp - 0x100]
    r9 = v3765;

    // 0x1410c42f4: mov rax, r9
    rax = v6607;

    // 0x1410c42f7: sub rax, qword ptr [rbp - 0x28]
    rax = v6609;

    // 0x1410c42fb: mov rcx, r15
    rcx = v6447;

    // 0x1410c42fe: or rcx, rdi
    rcx = v6522;

    // 0x1410c4308: or r12, rcx
    r12 = t147;

    // 0x1410c430b: or r12, rdx
    r12 = v6646;

    // 0x1410c430e: imul r12, rax
    r12 = t148;

    // 0x1410c4312: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5275;

    // 0x1410c4319: or rcx, qword ptr [rbp - 0xc8]
    rcx = t149;

    // 0x1410c4320: mov rax, qword ptr [rbp - 0x20]
    rax = v5470;

    // 0x1410c4324: or rax, rcx
    rax = t150;

    // 0x1410c4339: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3791;

    // 0x1410c433d: imul rdi, rdx
    rdi = t151;

    // 0x1410c4341: or rbx, rax
    rbx = t152;

    // 0x1410c4344: imul rbx, rdx
    rbx = t153;

    // 0x1410c4352: mov rsi, rbx
    rsi = v6710;

    // 0x1410c4355: imul rsi, r14
    rsi = t154;

    // 0x1410c4359: add rsi, rdi
    rsi = t155;

    // 0x1410c435c: mov r8, r10
    r8 = v6491;

    // 0x1410c435f: or r8, r9
    r8 = v6607;

    // 0x1410c4362: lea rdi, [r10 + r9]
    rdi = v6607;

    // 0x1410c4366: mov rcx, rdi
    rcx = v6739;

    // 0x1410c436c: add r11, r13
    r11 = v6584;

    // 0x1410c4373: mov r13, qword ptr [rbp - 0x28]
    r13 = v3003;

    // 0x1410c4377: add r12, r13
    r12 = v6660;

    // 0x1410c4382: imul r8, rdx
    r8 = t156;

    // 0x1410c4386: mov rax, r10
    rax = v6491;

    // 0x1410c4396: and rcx, r12
    rcx = t157;

    // 0x1410c4399: shr r9, 0x29
    r9 = t158;

    // 0x1410c43a4: or r11d, r9d
    r11 = t159;

    // 0x1410c43aa: adc r10d, r9d
    r10 = t160;

    // 0x1410c43b3: sbb r10d, r11d
    r10 = t161;

    // 0x1410c43b6: imul rbx, r15
    rbx = t162;

    // 0x1410c43ba: add rdi, r8
    rdi = v6793;

    // 0x1410c43bd: shl r10, 0x29
    r10 = t163;

    // 0x1410c43c1: add rdi, r10
    rdi = t164;

    // 0x1410c43c4: imul rdx, r14
    rdx = t165;

    // 0x1410c43c8: add rdi, rbx
    rdi = t166;

    // 0x1410c43cb: add rdx, rbx
    rdx = t167;

    // 0x1410c43ce: mov r8, qword ptr [rbp - 0x18]
    r8 = v5967;

    // 0x1410c43d2: imul rdi, r8
    rdi = v6911;

    // 0x1410c43d6: add rsi, rdi
    rsi = t168;

    // 0x1410c43d9: sub rdx, rdi
    rdx = t169;

    // 0x1410c43dc: mov rdi, qword ptr [rbp - 8]
    rdi = v6093;

    // 0x1410c43e4: add rdx, rsi
    rdx = v6933;

    // 0x1410c43eb: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5496;

    // 0x1410c440f: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3306;

    // 0x1410c441e: add rax, r13
    rax = v6770;

    // 0x1410c442f: add rcx, r10
    rcx = v6988;

    // 0x1410c4437: add rax, rcx
    rax = v7020;

    // 0x1410c443a: sub r10, rcx
    r10 = v6988;

    // 0x1410c443d: mov rcx, r10
    rcx = v7032;

    // 0x1410c4440: sub rcx, r13
    rcx = v7040;

    // 0x1410c4443: add rcx, qword ptr [rbp - 0x118]
    rcx = v3267;

    // 0x1410c444a: add rcx, rdx
    rcx = v7050;

    // 0x1410c444d: imul rcx, r8
    rcx = v7058;

    // 0x1410c4451: add rax, rcx
    rax = v7066;

    // 0x1410c445b: add r10, rax
    r10 = v7070;

    // 0x1410c4468: mov rax, qword ptr [rbp - 0xa0]
    rax = v3293;

    // 0x1410c446f: imul r11, rax
    r11 = t170;

    // 0x1410c4477: add r11, rax
    r11 = v7100;

    // 0x1410c447a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6675;

    // 0x1410c447e: or rdx, qword ptr [rbp - 0x40]
    rdx = t171;

    // 0x1410c4482: or rdx, rdi
    rdx = v7120;

    // 0x1410c448f: imul rax, rdx
    rax = t172;

    // 0x1410c449d: add r12, rax
    r12 = t173;

    // 0x1410c44b2: imul rax, rdx
    rax = t174;

    // 0x1410c44c0: add r15, rax
    r15 = t175;

    // 0x1410c44d5: imul rax, rdx
    rax = t176;

    // 0x1410c44e3: add rbx, rax
    rbx = t177;

    // 0x1410c44e6: imul rbx, qword ptr [rbp - 0x90]
    rbx = t178;

    // 0x1410c44ee: mov r9, qword ptr [rbp - 0x130]
    r9 = v3778;

    // 0x1410c44f5: mov r13d, r9d
    r13 = t179;

    // 0x1410c44fd: and r13d, edx
    r13 = t180;

    // 0x1410c4505: mov eax, r9d
    rax = t181;

    // 0x1410c4508: and eax, edi
    rax = t182;

    // 0x1410c450a: add eax, eax
    rax = t183;

    // 0x1410c450c: add edi, r9d
    rdi = t184;

    // 0x1410c450f: and edi, edx
    rdi = t185;

    // 0x1410c4511: neg eax
    rax = t186;

    // 0x1410c4513: lea r8d, [r9 + rax]
    r8 = t187;

    // 0x1410c4517: add r8d, 0xa5fe4
    r8 = t188;

    // 0x1410c451e: and r8d, edx
    r8 = t189;

    // 0x1410c4521: mov rcx, r9
    rcx = v7194;

    // 0x1410c4524: shr rcx, 0x16
    rcx = t190;

    // 0x1410c4528: mov r14d, ecx
    r14 = t191;

    // 0x1410c452b: and r14d, edx
    r14 = t192;

    // 0x1410c4533: mov rdx, r9
    rdx = v7194;

    // 0x1410c4536: shr rdx, 0x15
    rdx = t193;

    // 0x1410c453a: and edx, 0x9fe46
    rdx = t194;

    // 0x1410c4545: seta sil
    rsi = t195;

    // 0x1410c454c: adc ecx, 0x24ff23
    rcx = t196;

    // 0x1410c4552: mov r13d, ecx
    r13 = t196;

    // 0x1410c4555: sub r13d, edx
    r13 = t197;

    // 0x1410c4558: sub r13d, esi
    r13 = t198;

    // 0x1410c455b: mov edi, r13d
    rdi = t198;

    // 0x1410c455e: shl r13, 0x16
    r13 = t199;

    // 0x1410c4562: or r8, r13
    r8 = t200;

    // 0x1410c4565: and edi, eax
    rdi = t201;

    // 0x1410c4567: and ecx, eax
    rcx = t202;

    // 0x1410c4569: mov r13, r9
    r13 = v7194;

    // 0x1410c456c: shr r13, 0x2c
    r13 = t203;

    // 0x1410c4570: shr r9, 0x2b
    r9 = t204;

    // 0x1410c4574: and r9d, 0xa3bef
    r9 = t205;

    // 0x1410c457d: or edx, esi
    rdx = t206;

    // 0x1410c457f: sete al
    rax = t207;

    // 0x1410c4582: and eax, esi
    rax = t208;

    // 0x1410c4588: seta dl
    rdx = t209;

    // 0x1410c458b: or edx, eax
    rdx = t210;

    // 0x1410c458d: add edx, r9d
    rdx = t211;

    // 0x1410c4593: mov rax, qword ptr [rbp - 0xd8]
    rax = v2673;

    // 0x1410c459a: mov r14, qword ptr [rbp - 0x48]
    r14 = v6266;

    // 0x1410c45a1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6558;

    // 0x1410c45a9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6751;

    // 0x1410c45b1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6772;

    // 0x1410c45b9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6955;

    // 0x1410c45e7: mov r12, rax
    r12 = v7493;

    // 0x1410c45ea: adc r13d, 0
    r13 = t212;

    // 0x1410c45ee: sub r13d, edx
    r13 = t213;

    // 0x1410c45fb: and r8, rax
    r8 = t214;

    // 0x1410c45fe: add r13d, 0xd1df7
    r13 = t215;

    // 0x1410c4605: shl r13, 0x2c
    r13 = t216;

    // 0x1410c4609: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3843;

    // 0x1410c4610: sub r8, rdi
    r8 = t217;

    // 0x1410c4613: add r8, r13
    r8 = t218;

    // 0x1410c4616: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5151;

    // 0x1410c461d: imul r8, r9
    r8 = v7670;

    // 0x1410c462b: imul rcx, rdi
    rcx = t219;

    // 0x1410c462f: sub rcx, r8
    rcx = t220;

    // 0x1410c4632: mov r10, qword ptr [rbp - 0x68]
    r10 = v5496;

    // 0x1410c4636: imul rcx, r10
    rcx = t221;

    // 0x1410c463a: lea rax, [r8 + rdi]
    rax = t222;

    // 0x1410c463e: add rax, rcx
    rax = t223;

    // 0x1410c4641: add rcx, r8
    rcx = t224;

    // 0x1410c4644: mov r8, qword ptr [rbp - 0x88]
    r8 = v4518;

    // 0x1410c464b: sub r8, rcx
    r8 = t225;

    // 0x1410c464e: sub r8, rdi
    r8 = t226;

    // 0x1410c465b: imul rdx, rdi
    rdx = t227;

    // 0x1410c4669: imul rsi, rdi
    rsi = t228;

    // 0x1410c466d: sub rdx, rcx
    rdx = t229;

    // 0x1410c4670: sub rsi, rcx
    rsi = t230;

    // 0x1410c4673: mov r11, qword ptr [rbp - 0x10]
    r11 = v5587;

    // 0x1410c4677: imul rdx, r11
    rdx = v7752;

    // 0x1410c467b: add rax, rdx
    rax = t231;

    // 0x1410c467e: mov rcx, r8
    rcx = v7732;

    // 0x1410c4681: sub rcx, rdx
    rcx = t232;

    // 0x1410c4684: sub rsi, rdx
    rsi = t233;

    // 0x1410c4687: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5967;

    // 0x1410c468b: imul rcx, rbx
    rcx = v7784;

    // 0x1410c468f: add rax, rcx
    rax = t234;

    // 0x1410c4692: sub rsi, rcx
    rsi = t235;

    // 0x1410c4695: mov r15, qword ptr [rbp - 8]
    r15 = v6093;

    // 0x1410c469d: add rsi, rax
    rsi = v7806;

    // 0x1410c46b6: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3726;

    // 0x1410c46bd: mov rcx, rdi
    rcx = v7856;

    // 0x1410c46d0: add rdx, qword ptr [rbp - 0xe8]
    rdx = t236;

    // 0x1410c46db: imul rdx, r10
    rdx = t237;

    // 0x1410c46df: add rax, rdx
    rax = t238;

    // 0x1410c46e2: sub rcx, rdx
    rcx = t239;

    // 0x1410c46ef: sub rdx, rax
    rdx = t240;

    // 0x1410c46f2: imul rdx, r11
    rdx = v7916;

    // 0x1410c46f6: sub rcx, rdx
    rcx = t241;

    // 0x1410c4703: add rsi, rcx
    rsi = t242;

    // 0x1410c4706: add rdx, rax
    rdx = t243;

    // 0x1410c4713: add rax, rdx
    rax = t244;

    // 0x1410c471a: add rax, rsi
    rax = v7956;

    // 0x1410c4732: mov r8, qword ptr [rbp - 0x80]
    r8 = v3336;

    // 0x1410c4736: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5200;

    // 0x1410c473d: sub rdx, r8
    rdx = t245;

    // 0x1410c4740: sub rdx, rdi
    rdx = t246;

    // 0x1410c474d: add rcx, rdx
    rcx = t247;

    // 0x1410c4750: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5181;

    // 0x1410c4757: add rsi, r8
    rsi = t248;

    // 0x1410c4764: add rdx, rsi
    rdx = t249;

    // 0x1410c4767: imul rcx, r11
    rcx = v8019;

    // 0x1410c476b: add rdx, rcx
    rdx = t250;

    // 0x1410c479e: mov rdi, r9
    rdi = v7678;

    // 0x1410c47a1: imul rax, r9
    rax = v8102;

    // 0x1410c47af: imul rdi, rcx
    rdi = v8110;

    // 0x1410c47c0: imul rcx, r10
    rcx = t251;

    // 0x1410c47c4: sub rdi, rcx
    rdi = t252;

    // 0x1410c47d1: add rdx, rdi
    rdx = t253;

    // 0x1410c47d4: imul rdx, r11
    rdx = v8140;

    // 0x1410c47d8: sub rdi, rdx
    rdi = t254;

    // 0x1410c47e5: add rsi, rdi
    rsi = t255;

    // 0x1410c47e8: imul rsi, rbx
    rsi = v8162;

    // 0x1410c47ec: sub rdi, rsi
    rdi = t256;

    // 0x1410c47ef: mov r9, rdi
    r9 = v8174;

    // 0x1410c47fc: add rdi, r9
    rdi = t257;

    // 0x1410c4806: add rax, rcx
    rax = t258;

    // 0x1410c4809: add rax, rdx
    rax = t259;

    // 0x1410c480c: add rax, rsi
    rax = t260;

    // 0x1410c480f: add rax, rdi
    rax = v8222;

    // 0x1410c481c: add rcx, rax
    rcx = t261;

    // 0x1410c481f: add rcx, r14
    rcx = t262;

    // 0x1410c4829: pop rbp
    rbp = v2057;

    // 0x1403a92f1: mov rsp, r12
    rsp = v7615;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7508;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7521;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7534;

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
    r9 = v7547;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7090;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7110;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7150;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7170;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7190;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7828;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8288;

    // 0x14014ff7b: mov rax, rcx
    rax = v8282;

    // 0x14014ff88: mov r10, rsi
    r10 = v8416;

    // 0x14014ff8b: imul r10, r8
    r10 = t263;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8424;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t264;

    // 0x14014ff96: mov rcx, r10
    rcx = v8424;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t265;

    // 0x14014ff9d: shr rbx, cl
    rbx = t266;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8338;

    // 0x14014ffa3: xor rbx, r10
    rbx = t267;

    // 0x14014ffa6: imul rbx, r8
    rbx = t268;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t269;

    // 0x14014ffad: shl rax, 0x30
    rax = t270;

    // 0x14014ffb1: or rax, r9
    rax = t271;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t272;

    // 0x14014ffc9: neg rcx
    rcx = t273;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t274;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t275;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t276;

    // 0x14014fff8: imul rdx, rbx
    rdx = t277;

    // 0x140150003: sub r9, rdx
    r9 = t278;

    // 0x140150006: mov rdx, rax
    rdx = v8480;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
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
    *(uint8_t*)0x7fff001fee77 = t286;
    *(uint8_t*)0x7fff001fee76 = t287;
    *(uint8_t*)0x7fff001fee75 = t288;
    *(uint8_t*)0x7fff001fee74 = t289;
    *(uint8_t*)0x7fff001fee73 = t290;
    *(uint8_t*)0x7fff001fee72 = t291;
    *(uint8_t*)0x7fff001fee71 = t292;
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
    *(uint8_t*)0x7fff001fee97 = t293;
    *(uint8_t*)0x7fff001fee96 = t294;
    *(uint8_t*)0x7fff001fee95 = t295;
    *(uint8_t*)0x7fff001fee94 = t296;
    *(uint8_t*)0x7fff001fee93 = t297;
    *(uint8_t*)0x7fff001fee92 = t298;
    *(uint8_t*)0x7fff001fee91 = t299;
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
    *(uint8_t*)0x7fff001feecf = t300;
    *(uint8_t*)0x7fff001feece = t301;
    *(uint8_t*)0x7fff001feecd = t302;
    *(uint8_t*)0x7fff001feecc = t303;
    *(uint8_t*)0x7fff001feecb = t304;
    *(uint8_t*)0x7fff001feeca = t305;
    *(uint8_t*)0x7fff001feec9 = t306;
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
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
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
    *(uint8_t*)0x7fff001fef2f = t314;
    *(uint8_t*)0x7fff001fef2e = t315;
    *(uint8_t*)0x7fff001fef2d = t316;
    *(uint8_t*)0x7fff001fef2c = t317;
    *(uint8_t*)0x7fff001fef2b = t318;
    *(uint8_t*)0x7fff001fef2a = t319;
    *(uint8_t*)0x7fff001fef29 = t320;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t321;
    *(uint8_t*)0x7fff001fef3e = t322;
    *(uint8_t*)0x7fff001fef3d = t323;
    *(uint8_t*)0x7fff001fef3c = t324;
    *(uint8_t*)0x7fff001fef3b = t325;
    *(uint8_t*)0x7fff001fef3a = t326;
    *(uint8_t*)0x7fff001fef39 = t327;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t328;
    *(uint8_t*)0x7fff001fef46 = t329;
    *(uint8_t*)0x7fff001fef45 = t330;
    *(uint8_t*)0x7fff001fef44 = t331;
    *(uint8_t*)0x7fff001fef43 = t332;
    *(uint8_t*)0x7fff001fef42 = t333;
    *(uint8_t*)0x7fff001fef41 = t334;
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
    *(uint8_t*)0x7fff001fef67 = t335;
    *(uint8_t*)0x7fff001fef66 = t336;
    *(uint8_t*)0x7fff001fef65 = t337;
    *(uint8_t*)0x7fff001fef64 = t338;
    *(uint8_t*)0x7fff001fef63 = t339;
    *(uint8_t*)0x7fff001fef62 = t340;
    *(uint8_t*)0x7fff001fef61 = t341;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t342;
    *(uint8_t*)0x7fff001fef96 = t343;
    *(uint8_t*)0x7fff001fef95 = t344;
    *(uint8_t*)0x7fff001fef94 = t345;
    *(uint8_t*)0x7fff001fef93 = t346;
    *(uint8_t*)0x7fff001fef92 = t347;
    *(uint8_t*)0x7fff001fef91 = t348;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t349;
    *(uint8_t*)0x7fff001fef9e = t350;
    *(uint8_t*)0x7fff001fef9d = t351;
    *(uint8_t*)0x7fff001fef9c = t352;
    *(uint8_t*)0x7fff001fef9b = t353;
    *(uint8_t*)0x7fff001fef9a = t354;
    *(uint8_t*)0x7fff001fef99 = t355;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t356;
    *(uint8_t*)0x7fff001fefb6 = t357;
    *(uint8_t*)0x7fff001fefb5 = t358;
    *(uint8_t*)0x7fff001fefb4 = t359;
    *(uint8_t*)0x7fff001fefb3 = t360;
    *(uint8_t*)0x7fff001fefb2 = t361;
    *(uint8_t*)0x7fff001fefb1 = t362;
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

    // 0x140417c10: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401e322c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401e323d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410c36ab: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410c36be: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x1410c36de: cmp r13, rax
    *(bytes<0>*)<sym> = 0x32c330615cd6e03b;

    // 0x1410c36e4: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2826;

    // 0x1410c36f4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x32c330615cd6e03c;

    // 0x1410c36fa: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2856;

    // 0x1410c371b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x170bfce3cbb40731;

    // 0x1410c3721: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2902;

    // 0x1410c3731: cmp r13, rax
    *(bytes<0>*)<sym> = 0x170bfce3cbb40732;

    // 0x1410c373a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2932;

    // 0x1410c3751: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2958;

    // 0x1410c379c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3003;

    // 0x1410c380f: cmp rbx, rdx
    *(bytes<0>*)<sym> = v3202;

    // 0x1410c381b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410c3853: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t363;
    *(uint8_t*)0x7fff001fed96 = t364;
    *(uint8_t*)0x7fff001fed95 = t365;
    *(uint8_t*)0x7fff001fed94 = t366;
    *(uint8_t*)0x7fff001fed93 = t367;
    *(uint8_t*)0x7fff001fed92 = t368;
    *(uint8_t*)0x7fff001fed91 = t369;
    *(uint64_t*)0x7fff001fed90 = v3293;

    // 0x1410c385d: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t370;
    *(uint8_t*)0x7fff001fed2e = t371;
    *(uint8_t*)0x7fff001fed2d = t372;
    *(uint8_t*)0x7fff001fed2c = t373;
    *(uint8_t*)0x7fff001fed2b = t374;
    *(uint8_t*)0x7fff001fed2a = t375;
    *(uint8_t*)0x7fff001fed29 = t376;
    *(uint64_t*)0x7fff001fed28 = v3306;

    // 0x1410c3864: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0xe0;
    *(uint8_t*)0x7fff001fed1e = 0xf0;
    *(uint8_t*)0x7fff001fed1d = 0x90;
    *(uint8_t*)0x7fff001fed1c = 0xef;
    *(uint8_t*)0x7fff001fed1b = 0xbc;
    *(uint8_t*)0x7fff001fed1a = 0xf8;
    *(uint8_t*)0x7fff001fed19 = 0x71;
    *(uint64_t*)0x7fff001fed18 = v3267;

    // 0x1410c3873: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3336;

    // 0x1410c388b: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xfffffeefbcf8713a;

    // 0x1410c397a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7d1883209439e066;

    // 0x1410c3987: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3685;

    // 0x1410c39a8: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xae;
    *(uint8_t*)0x7fff001fed8e = 0x77;
    *(uint8_t*)0x7fff001fed8d = 0xfe;
    *(uint8_t*)0x7fff001fed8c = 0x43;
    *(uint8_t*)0x7fff001fed8b = 0x37;
    *(uint8_t*)0x7fff001fed8a = 0x3b;
    *(uint8_t*)0x7fff001fed89 = 0xe3;
    *(uint64_t*)0x7fff001fed88 = v3726;

    // 0x1410c39b4: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t377;
    *(uint8_t*)0x7fff001fedd6 = t378;
    *(uint8_t*)0x7fff001fedd5 = t379;
    *(uint8_t*)0x7fff001fedd4 = t380;
    *(uint8_t*)0x7fff001fedd3 = t381;
    *(uint8_t*)0x7fff001fedd2 = t382;
    *(uint8_t*)0x7fff001fedd1 = t383;
    *(uint64_t*)0x7fff001fedd0 = v3739;

    // 0x1410c39bd: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t384;
    *(uint8_t*)0x7fff001fee06 = t385;
    *(uint8_t*)0x7fff001fee05 = t386;
    *(uint8_t*)0x7fff001fee04 = t387;
    *(uint8_t*)0x7fff001fee03 = t388;
    *(uint8_t*)0x7fff001fee02 = t389;
    *(uint8_t*)0x7fff001fee01 = t390;
    *(uint64_t*)0x7fff001fee00 = v3752;

    // 0x1410c39c6: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t391;
    *(uint8_t*)0x7fff001fed36 = t392;
    *(uint8_t*)0x7fff001fed35 = t393;
    *(uint8_t*)0x7fff001fed34 = t394;
    *(uint8_t*)0x7fff001fed33 = t395;
    *(uint8_t*)0x7fff001fed32 = t396;
    *(uint8_t*)0x7fff001fed31 = t397;
    *(uint64_t*)0x7fff001fed30 = v3765;

    // 0x1410c39d5: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t398;
    *(uint8_t*)0x7fff001fed06 = t399;
    *(uint8_t*)0x7fff001fed05 = t400;
    *(uint8_t*)0x7fff001fed04 = t401;
    *(uint8_t*)0x7fff001fed03 = t402;
    *(uint8_t*)0x7fff001fed02 = t403;
    *(uint8_t*)0x7fff001fed01 = t404;
    *(uint64_t*)0x7fff001fed00 = v3778;

    // 0x1410c39e4: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t405;
    *(uint8_t*)0x7fff001fedbe = t406;
    *(uint8_t*)0x7fff001fedbd = t407;
    *(uint8_t*)0x7fff001fedbc = t408;
    *(uint8_t*)0x7fff001fedbb = t409;
    *(uint8_t*)0x7fff001fedba = t410;
    *(uint8_t*)0x7fff001fedb9 = t411;
    *(uint64_t*)0x7fff001fedb8 = v3791;

    // 0x1410c39f0: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3804;

    // 0x1410c39ff: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3817;

    // 0x1410c3a0e: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t412;
    *(uint8_t*)0x7fff001feda6 = t413;
    *(uint8_t*)0x7fff001feda5 = t414;
    *(uint8_t*)0x7fff001feda4 = t415;
    *(uint8_t*)0x7fff001feda3 = t416;
    *(uint8_t*)0x7fff001feda2 = t417;
    *(uint8_t*)0x7fff001feda1 = t418;
    *(uint64_t*)0x7fff001feda0 = v3830;

    // 0x1410c3a1d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t419;
    *(uint8_t*)0x7fff001fecfe = t420;
    *(uint8_t*)0x7fff001fecfd = t421;
    *(uint8_t*)0x7fff001fecfc = t422;
    *(uint8_t*)0x7fff001fecfb = t423;
    *(uint8_t*)0x7fff001fecfa = t424;
    *(uint8_t*)0x7fff001fecf9 = t425;
    *(uint64_t*)0x7fff001fecf8 = v3843;

    // 0x1410c3a24: mov qword ptr [r11 + rax], rcx
    *(uint8_t*)0x7fff001ff07f = 0xe0;
    *(uint8_t*)0x7fff001ff07e = 0xf0;
    *(uint8_t*)0x7fff001ff07d = 0x90;
    *(uint8_t*)0x7fff001ff07c = 0xef;
    *(uint8_t*)0x7fff001ff07b = 0xbc;
    *(uint8_t*)0x7fff001ff07a = 0xf8;
    *(uint8_t*)0x7fff001ff079 = 0x71;
    *(uint64_t*)0x7fff001ff078 = v3718;

    // 0x1410c3a28: lea eax, [r9 + 8]
    *(bytes<0>*)<sym> = t426;

    // 0x1410c3a31: and eax, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x1410c3a36: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t428;
    *(uint8_t*)0x7fff001fedde = t429;
    *(uint8_t*)0x7fff001feddd = t430;
    *(uint8_t*)0x7fff001feddc = t431;
    *(uint8_t*)0x7fff001feddb = t432;
    *(uint8_t*)0x7fff001fedda = t433;
    *(uint8_t*)0x7fff001fedd9 = t434;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x1410c3a40: cmp eax, 8
    *(bytes<0>*)<sym> = t435;

    // 0x1410c3a46: add ecx, edx
    *(bytes<0>*)<sym> = t436;

    // 0x1410c3a5c: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t437;

    // 0x1410c3a66: and r10d, edx
    *(bytes<0>*)<sym> = t438;

    // 0x1410c3a69: add r10d, esi
    *(bytes<0>*)<sym> = t439;

    // 0x1410c3a9c: mov byte ptr [rdx + rax], cl
    *(uint8_t*)0x7fff001fed80 = t440;
    *(uint8_t*)0x7fff001fed80 = t440;

    // 0x1410c3c03: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410c3c13: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4434;

    // 0x1410c3c4d: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4505;

    // 0x1410c3c58: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4518;

    // 0x1410c3c6a: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4537;

    // 0x1410c3c9b: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0xf1;
    *(uint8_t*)0x7fff001fedc6 = 0x6e;
    *(uint8_t*)0x7fff001fedc5 = 0x66;
    *(uint8_t*)0x7fff001fedc4 = 0xde;
    *(uint8_t*)0x7fff001fedc3 = 0xf2;
    *(uint8_t*)0x7fff001fedc2 = 0x41;
    *(uint8_t*)0x7fff001fedc1 = 0xa3;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x1410c3cf7: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4691;

    // 0x1410c3dbd: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3;
    *(uint64_t*)0x7fff001fed70 = v4925;

    // 0x1410c3e09: cmp rbx, rcx
    *(bytes<0>*)<sym> = t441;

    // 0x1410c3e10: and r14d, edi
    *(bytes<0>*)<sym> = t442;

    // 0x1410c3e79: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5151;

    // 0x1410c3e97: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t443;
    *(uint8_t*)0x7fff001fed9e = t444;
    *(uint8_t*)0x7fff001fed9d = t445;
    *(uint8_t*)0x7fff001fed9c = t446;
    *(uint8_t*)0x7fff001fed9b = t447;
    *(uint8_t*)0x7fff001fed9a = t448;
    *(uint8_t*)0x7fff001fed99 = t449;
    *(uint64_t*)0x7fff001fed98 = v5181;

    // 0x1410c3ea1: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t450;
    *(uint8_t*)0x7fff001fed46 = t451;
    *(uint8_t*)0x7fff001fed45 = t452;
    *(uint8_t*)0x7fff001fed44 = t453;
    *(uint8_t*)0x7fff001fed43 = t454;
    *(uint8_t*)0x7fff001fed42 = t455;
    *(uint8_t*)0x7fff001fed41 = t456;
    *(uint64_t*)0x7fff001fed40 = v5200;

    // 0x1410c3eb6: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t457;
    *(uint8_t*)0x7fff001fed7e = t458;
    *(uint8_t*)0x7fff001fed7d = t459;
    *(uint8_t*)0x7fff001fed7c = t460;
    *(uint8_t*)0x7fff001fed7b = t461;
    *(uint8_t*)0x7fff001fed7a = t462;
    *(uint8_t*)0x7fff001fed79 = t463;
    *(uint64_t*)0x7fff001fed78 = v5227;

    // 0x1410c3ece: cmp r8, rcx
    *(bytes<0>*)<sym> = t464;

    // 0x1410c3ed5: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5275;

    // 0x1410c3f0c: and edi, r9d
    *(bytes<0>*)<sym> = t465;

    // 0x1410c3f21: cmp rbx, rcx
    *(bytes<0>*)<sym> = t466;

    // 0x1410c3f28: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5380;

    // 0x1410c3f6e: cmp r15, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x1410c3f75: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5470;

    // 0x1410c3f81: and ecx, r8d
    *(bytes<0>*)<sym> = t468;

    // 0x1410c3f84: and ecx, edi
    *(bytes<0>*)<sym> = t469;

    // 0x1410c3f89: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t470;
    *(uint8_t*)0x7fff001fedce = t471;
    *(uint8_t*)0x7fff001fedcd = t472;
    *(uint8_t*)0x7fff001fedcc = t473;
    *(uint8_t*)0x7fff001fedcb = t474;
    *(uint8_t*)0x7fff001fedca = t475;
    *(uint8_t*)0x7fff001fedc9 = t476;
    *(uint64_t*)0x7fff001fedc8 = v5496;

    // 0x1410c3fbc: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t477;
    *(uint8_t*)0x7fff001fed4e = t478;
    *(uint8_t*)0x7fff001fed4d = t479;
    *(uint8_t*)0x7fff001fed4c = t480;
    *(uint8_t*)0x7fff001fed4b = t481;
    *(uint8_t*)0x7fff001fed4a = t482;
    *(uint8_t*)0x7fff001fed49 = t483;
    *(uint64_t*)0x7fff001fed48 = v5567;

    // 0x1410c3fca: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5587;

    // 0x1410c4001: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x58;
    *(uint8_t*)0x7fff001fedde = 0x51;
    *(uint8_t*)0x7fff001feddd = 0x1d;
    *(uint8_t*)0x7fff001feddc = 0x56;
    *(uint8_t*)0x7fff001feddb = 0x2c;
    *(uint8_t*)0x7fff001fedda = 0xe3;
    *(uint8_t*)0x7fff001fedd9 = 0x1e;
    *(uint64_t*)0x7fff001fedd8 = v5656;

    // 0x1410c4046: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1410c410a: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5967;

    // 0x1410c4150: mov qword ptr [r14 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6037;

    // 0x1410c416b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc01fe0325a465f4a;

    // 0x1410c4182: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6093;

    // 0x1410c41b5: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0xdf;
    *(uint8_t*)0x7fff001fede6 = 0x50;
    *(uint8_t*)0x7fff001fede5 = 0xf0;
    *(uint8_t*)0x7fff001fede4 = 0x30;
    *(uint8_t*)0x7fff001fede3 = 0xd7;
    *(uint8_t*)0x7fff001fede2 = 0x9b;
    *(uint8_t*)0x7fff001fede1 = 0x35;
    *(uint64_t*)0x7fff001fede0 = v6164;

    // 0x1410c41fd: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t484;
    *(uint8_t*)0x7fff001fedee = t485;
    *(uint8_t*)0x7fff001feded = t486;
    *(uint8_t*)0x7fff001fedec = t487;
    *(uint8_t*)0x7fff001fedeb = t488;
    *(uint8_t*)0x7fff001fedea = t489;
    *(uint8_t*)0x7fff001fede9 = t490;
    *(uint64_t*)0x7fff001fede8 = v6266;

    // 0x1410c4223: cmp edi, eax
    *(bytes<0>*)<sym> = 0x1000;

    // 0x1410c423a: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410c42d0: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t491;
    *(uint8_t*)0x7fff001fedd6 = t492;
    *(uint8_t*)0x7fff001fedd5 = t493;
    *(uint8_t*)0x7fff001fedd4 = t494;
    *(uint8_t*)0x7fff001fedd3 = t495;
    *(uint8_t*)0x7fff001fedd2 = t496;
    *(uint8_t*)0x7fff001fedd1 = t497;
    *(uint64_t*)0x7fff001fedd0 = v6558;

    // 0x1410c4304: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6628;

    // 0x1410c4327: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t498;
    *(uint8_t*)0x7fff001fee16 = t499;
    *(uint8_t*)0x7fff001fee15 = t500;
    *(uint8_t*)0x7fff001fee14 = t501;
    *(uint8_t*)0x7fff001fee13 = t502;
    *(uint8_t*)0x7fff001fee12 = t503;
    *(uint8_t*)0x7fff001fee11 = t504;
    *(uint64_t*)0x7fff001fee10 = v6675;

    // 0x1410c436f: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t505;
    *(uint8_t*)0x7fff001fedfe = t506;
    *(uint8_t*)0x7fff001fedfd = t507;
    *(uint8_t*)0x7fff001fedfc = t508;
    *(uint8_t*)0x7fff001fedfb = t509;
    *(uint8_t*)0x7fff001fedfa = t510;
    *(uint8_t*)0x7fff001fedf9 = t511;
    *(uint64_t*)0x7fff001fedf8 = v6751;

    // 0x1410c437a: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t512;
    *(uint8_t*)0x7fff001fee06 = t513;
    *(uint8_t*)0x7fff001fee05 = t514;
    *(uint8_t*)0x7fff001fee04 = t515;
    *(uint8_t*)0x7fff001fee03 = t516;
    *(uint8_t*)0x7fff001fee02 = t517;
    *(uint8_t*)0x7fff001fee01 = t518;
    *(uint64_t*)0x7fff001fee00 = v6772;

    // 0x1410c43a4: or r11d, r9d
    *(bytes<0>*)<sym> = t519;

    // 0x1410c43a7: cmp rcx, rax
    *(bytes<0>*)<sym> = v6808;

    // 0x1410c43aa: adc r10d, r9d
    *(bytes<0>*)<sym> = t520;

    // 0x1410c43b0: cmp rcx, rdi
    *(bytes<0>*)<sym> = v6808;

    // 0x1410c43b3: sbb r10d, r11d
    *(bytes<0>*)<sym> = t521;

    // 0x1410c43e7: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t522;
    *(uint8_t*)0x7fff001fedbe = t523;
    *(uint8_t*)0x7fff001fedbd = t524;
    *(uint8_t*)0x7fff001fedbc = t525;
    *(uint8_t*)0x7fff001fedbb = t526;
    *(uint8_t*)0x7fff001fedba = t527;
    *(uint8_t*)0x7fff001fedb9 = t528;
    *(uint64_t*)0x7fff001fedb8 = v6955;

    // 0x1410c44f5: mov r13d, r9d
    *(bytes<0>*)<sym> = t529;

    // 0x1410c44fd: and r13d, edx
    *(bytes<0>*)<sym> = t530;

    // 0x1410c4505: mov eax, r9d
    *(bytes<0>*)<sym> = t529;

    // 0x1410c4508: and eax, edi
    *(bytes<0>*)<sym> = t531;

    // 0x1410c450a: add eax, eax
    *(bytes<0>*)<sym> = t532;

    // 0x1410c450c: add edi, r9d
    *(bytes<0>*)<sym> = t533;

    // 0x1410c450f: and edi, edx
    *(bytes<0>*)<sym> = t534;

    // 0x1410c4511: neg eax
    *(bytes<0>*)<sym> = t535;

    // 0x1410c4513: lea r8d, [r9 + rax]
    *(bytes<0>*)<sym> = t536;

    // 0x1410c4517: add r8d, 0xa5fe4
    *(bytes<0>*)<sym> = t537;

    // 0x1410c451e: and r8d, edx
    *(bytes<0>*)<sym> = t538;

    // 0x1410c4528: mov r14d, ecx
    *(bytes<0>*)<sym> = t539;

    // 0x1410c452b: and r14d, edx
    *(bytes<0>*)<sym> = t540;

    // 0x1410c453a: and edx, 0x9fe46
    *(bytes<0>*)<sym> = t541;

    // 0x1410c4542: cmp r8d, edi
    *(bytes<0>*)<sym> = t542;

    // 0x1410c4549: cmp edi, r13d
    *(bytes<0>*)<sym> = t543;

    // 0x1410c454c: adc ecx, 0x24ff23
    *(bytes<0>*)<sym> = t544;

    // 0x1410c4555: sub r13d, edx
    *(bytes<0>*)<sym> = t545;

    // 0x1410c4558: sub r13d, esi
    *(bytes<0>*)<sym> = t546;

    // 0x1410c4565: and edi, eax
    *(bytes<0>*)<sym> = t547;

    // 0x1410c4567: and ecx, eax
    *(bytes<0>*)<sym> = t548;

    // 0x1410c4574: and r9d, 0xa3bef
    *(bytes<0>*)<sym> = t549;

    // 0x1410c457d: or edx, esi
    *(bytes<0>*)<sym> = t550;

    // 0x1410c4582: and eax, esi
    *(bytes<0>*)<sym> = t551;

    // 0x1410c4586: cmp edi, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x1410c458b: or edx, eax
    *(bytes<0>*)<sym> = t553;

    // 0x1410c458d: add edx, r9d
    *(bytes<0>*)<sym> = t554;

    // 0x1410c4590: cmp ecx, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x1410c459e: mov qword ptr [rax], r14
    *(uint8_t*)0x7fff001fee47 = t556;
    *(uint8_t*)0x7fff001fee46 = t557;
    *(uint8_t*)0x7fff001fee45 = t558;
    *(uint8_t*)0x7fff001fee44 = t559;
    *(uint8_t*)0x7fff001fee43 = t560;
    *(uint8_t*)0x7fff001fee42 = t561;
    *(uint8_t*)0x7fff001fee41 = t562;
    *(uint64_t*)0x7fff001fee40 = v7495;

    // 0x1410c45a5: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t563;
    *(uint8_t*)0x7fff001fee4e = t564;
    *(uint8_t*)0x7fff001fee4d = t565;
    *(uint8_t*)0x7fff001fee4c = t566;
    *(uint8_t*)0x7fff001fee4b = t567;
    *(uint8_t*)0x7fff001fee4a = t568;
    *(uint8_t*)0x7fff001fee49 = t569;
    *(uint64_t*)0x7fff001fee48 = v7508;

    // 0x1410c45ad: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t570;
    *(uint8_t*)0x7fff001fee76 = t571;
    *(uint8_t*)0x7fff001fee75 = t572;
    *(uint8_t*)0x7fff001fee74 = t573;
    *(uint8_t*)0x7fff001fee73 = t574;
    *(uint8_t*)0x7fff001fee72 = t575;
    *(uint8_t*)0x7fff001fee71 = t576;
    *(uint64_t*)0x7fff001fee70 = v7521;

    // 0x1410c45b5: mov qword ptr [rax + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t577;
    *(uint8_t*)0x7fff001fee96 = t578;
    *(uint8_t*)0x7fff001fee95 = t579;
    *(uint8_t*)0x7fff001fee94 = t580;
    *(uint8_t*)0x7fff001fee93 = t581;
    *(uint8_t*)0x7fff001fee92 = t582;
    *(uint8_t*)0x7fff001fee91 = t583;
    *(uint64_t*)0x7fff001fee90 = v7534;

    // 0x1410c45bd: mov qword ptr [rax + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t584;
    *(uint8_t*)0x7fff001fef2e = t585;
    *(uint8_t*)0x7fff001fef2d = t586;
    *(uint8_t*)0x7fff001fef2c = t587;
    *(uint8_t*)0x7fff001fef2b = t588;
    *(uint8_t*)0x7fff001fef2a = t589;
    *(uint8_t*)0x7fff001fef29 = t590;
    *(uint64_t*)0x7fff001fef28 = v7547;

    // 0x1410c45c4: mov qword ptr [rax + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0xe0;
    *(uint8_t*)0x7fff001fef36 = 0xf0;
    *(uint8_t*)0x7fff001fef35 = 0x90;
    *(uint8_t*)0x7fff001fef34 = 0xef;
    *(uint8_t*)0x7fff001fef33 = 0xbc;
    *(uint8_t*)0x7fff001fef32 = 0xf8;
    *(uint8_t*)0x7fff001fef31 = 0x71;
    *(uint64_t*)0x7fff001fef30 = v7090;

    // 0x1410c45cb: mov qword ptr [rax + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t591;
    *(uint8_t*)0x7fff001fef46 = t592;
    *(uint8_t*)0x7fff001fef45 = t593;
    *(uint8_t*)0x7fff001fef44 = t594;
    *(uint8_t*)0x7fff001fef43 = t595;
    *(uint8_t*)0x7fff001fef42 = t596;
    *(uint8_t*)0x7fff001fef41 = t597;
    *(uint64_t*)0x7fff001fef40 = v7110;

    // 0x1410c45d2: mov qword ptr [rax + 0x108], r12
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7150;

    // 0x1410c45d9: mov qword ptr [rax + 0x128], r15
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7170;

    // 0x1410c45e0: mov qword ptr [rax + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t598;
    *(uint8_t*)0x7fff001fef96 = t599;
    *(uint8_t*)0x7fff001fef95 = t600;
    *(uint8_t*)0x7fff001fef94 = t601;
    *(uint8_t*)0x7fff001fef93 = t602;
    *(uint8_t*)0x7fff001fef92 = t603;
    *(uint8_t*)0x7fff001fef91 = t604;
    *(uint64_t*)0x7fff001fef90 = v7190;

    // 0x1410c45ea: adc r13d, 0
    *(bytes<0>*)<sym> = t605;

    // 0x1410c45ee: sub r13d, edx
    *(bytes<0>*)<sym> = t606;

    // 0x1410c45fe: add r13d, 0xd1df7
    *(bytes<0>*)<sym> = t607;

    // 0x1410c46a0: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t608;
    *(uint8_t*)0x7fff001fefb6 = t609;
    *(uint8_t*)0x7fff001fefb5 = t610;
    *(uint8_t*)0x7fff001fefb4 = t611;
    *(uint8_t*)0x7fff001fefb3 = t612;
    *(uint8_t*)0x7fff001fefb2 = t613;
    *(uint8_t*)0x7fff001fefb1 = t614;
    *(uint64_t*)0x7fff001fefb0 = v7828;

    // 0x1410c471d: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t615;
    *(uint8_t*)0x7fff001fefde = t616;
    *(uint8_t*)0x7fff001fefdd = t617;
    *(uint8_t*)0x7fff001fefdc = t618;
    *(uint8_t*)0x7fff001fefdb = t619;
    *(uint8_t*)0x7fff001fefda = t620;
    *(uint8_t*)0x7fff001fefd9 = t621;
    *(uint64_t*)0x7fff001fefd8 = v7968;

    // 0x1410c476e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t622;
    *(uint8_t*)0x7fff001fefe6 = t623;
    *(uint8_t*)0x7fff001fefe5 = t624;
    *(uint8_t*)0x7fff001fefe4 = t625;
    *(uint8_t*)0x7fff001fefe3 = t626;
    *(uint8_t*)0x7fff001fefe2 = t627;
    *(uint8_t*)0x7fff001fefe1 = t628;
    *(uint64_t*)0x7fff001fefe0 = v8051;

    // 0x1410c4780: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8070;

    // 0x1410c478c: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8083;

    // 0x1403a92f4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x92;
    *(uint64_t*)0x7fff001fee38 = 0x1403a92f9;

    // 0x1403a9301: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x93;
    *(uint64_t*)0x7fff001feff8 = 0x1403a9305;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t629;
    *(uint8_t*)0x7fff001feff6 = t630;
    *(uint8_t*)0x7fff001feff5 = t631;
    *(uint8_t*)0x7fff001feff4 = t632;
    *(uint8_t*)0x7fff001feff3 = t633;
    *(uint8_t*)0x7fff001feff2 = t634;
    *(uint8_t*)0x7fff001feff1 = t635;
    *(uint64_t*)0x7fff001feff0 = v8294;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t636;
    *(uint8_t*)0x7fff001fefee = t637;
    *(uint8_t*)0x7fff001fefed = t638;
    *(uint8_t*)0x7fff001fefec = t639;
    *(uint8_t*)0x7fff001fefeb = t640;
    *(uint8_t*)0x7fff001fefea = t641;
    *(uint8_t*)0x7fff001fefe9 = t642;
    *(uint64_t*)0x7fff001fefe8 = v8302;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t643;
    *(uint8_t*)0x7fff001fefe6 = t644;
    *(uint8_t*)0x7fff001fefe5 = t645;
    *(uint8_t*)0x7fff001fefe4 = t646;
    *(uint8_t*)0x7fff001fefe3 = t647;
    *(uint8_t*)0x7fff001fefe2 = t648;
    *(uint8_t*)0x7fff001fefe1 = t649;
    *(uint64_t*)0x7fff001fefe0 = v8334;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t650;
    *(uint8_t*)0x7fff001fefde = t651;
    *(uint8_t*)0x7fff001fefdd = t652;
    *(uint8_t*)0x7fff001fefdc = t653;
    *(uint8_t*)0x7fff001fefdb = t654;
    *(uint8_t*)0x7fff001fefda = t655;
    *(uint8_t*)0x7fff001fefd9 = t656;
    *(uint64_t*)0x7fff001fefd8 = v8332;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;
```
