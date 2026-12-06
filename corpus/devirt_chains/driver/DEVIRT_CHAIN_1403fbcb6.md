# Devirtualized pseudocode — chain driver_1403fbcb6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fbcb6` |
| seed | `0xc0d55c75810180c` |
| insns_emulated | `3519` |
| expected_insns | `886` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x923ace792ecdcc0d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 842 |
| raw mem_writes | 6241 |
| stmts after lifting | 2025 |
| constant-only writes before fold | 1178 |
| constant-only writes after fold  | 1178 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 605 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x923ace792ecdb7f7
   rcx = 0x0
   rdx = 0x40
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x923ace792ecdcc0f
```

## CSE common sub-expressions

```
    t1 = (v2859 - v2857)
    t2 = (v2850 + v2874)
    t3 = (v2890 + v2882)
    t4 = (v3317 + v2874)
    t5 = (v3332 + v3324)
    t6 = (v3511 + v2861)
    t7 = (v3513 + v3504)
    t8 = (v4464 ^ v4460)
    t9 = (v4466 * v4460)
   t10 = (v4477 >> 0x3c)
   t11 = (v4486 >> 0x20)
   t12 = (v4488 >> (zext<64>(extract<7:0>(v4479)) & 0x3f))
   t13 = (v4504 ^ v4502)
   t14 = (v4508 * v4502)
   t15 = (v4519 >> 0x3c)
   t16 = (v4528 >> 0x20)
   t17 = (v4530 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
   t18 = (v4495 ^ v4473)
   t19 = (v4544 * v4460)
   t20 = (v4537 ^ v4515)
   t21 = (v4555 * v4502)
   t22 = (v4568 ^ v4566)
   t23 = (v4570 * v4566)
   t24 = (v4581 >> 0x3c)
   t25 = (v4590 >> 0x20)
   t26 = (v4592 >> (zext<64>(extract<7:0>(v4583)) & 0x3f))
   t27 = (v4599 ^ v4577)
   t28 = (v4606 * v4566)
   t29 = (v4613 ^ v4551)
   t30 = (v4626 ^ v4624)
   t31 = (v4628 * v4624)
   t32 = (v4639 >> 0x3c)
   t33 = (v4648 >> 0x20)
   t34 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
   t35 = (v4664 ^ v4617)
   t36 = (v4657 ^ v4635)
   t37 = (v4673 * v4624)
   t38 = (v4680 ^ v4551)
   t39 = (v4691 ^ v4684)
   t40 = (v4562 ^ v4551)
   t41 = (v4718 + v4700)
   t42 = (v4693 | v4666)
   t43 = concat(0x0, ((v4740 == 1) ? 0x1 : 0x0))
   t44 = (v4746 ^ v4744)
   t45 = (v4748 * v4744)
   t46 = (v4759 >> 0x3c)
   t47 = (v4768 >> 0x20)
   t48 = (v4770 >> (zext<64>(extract<7:0>(v4761)) & 0x3f))
   t49 = (v4777 ^ v4755)
   t50 = (v4784 * v4744)
   t51 = (v4791 ^ v4551)
   t52 = concat(0x0, ((v4810 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4816)
   t54 = (v4720 * v4824)
   t55 = (v4888 - v4895)
   t56 = (v4907 + v4899)
   t57 = (v5125 - v4921)
   t58 = (v5354 - v4921)
   t59 = (v5356 - v5152)
   t60 = (v5372 + v5364)
   t61 = (v5737 - v4921)
   t62 = (v5739 - v5152)
   t63 = (v5774 + v5766)
   t64 = (v5788 + v4921)
   t65 = (v5817 - v5809)
   t66 = (v5831 ^ v5827)
   t67 = (v5833 * v5827)
   t68 = (v5844 >> 0x3c)
   t69 = (v5853 >> 0x20)
   t70 = (v5855 >> (zext<64>(extract<7:0>(v5846)) & 0x3f))
   t71 = (v5862 ^ v5840)
   t72 = (v5878 ^ v5876)
   t73 = (v5880 * v5876)
   t74 = (v5891 >> 0x3c)
   t75 = (v5900 >> 0x20)
   t76 = (v5902 >> (zext<64>(extract<7:0>(v5893)) & 0x3f))
   t77 = (v5869 * v5827)
   t78 = (v5909 ^ v5887)
   t79 = (v5920 * v5876)
   t80 = (v5927 ^ v5916)
   t81 = (v5940 ^ v5938)
   t82 = (v5942 * v5938)
   t83 = (v5953 >> 0x3c)
   t84 = (v5962 >> 0x20)
   t85 = (v5964 >> (zext<64>(extract<7:0>(v5955)) & 0x3f))
   t86 = (v5978 ^ v5931)
   t87 = (v5971 ^ v5949)
   t88 = (v5987 * v5938)
   t89 = (v5994 ^ v5916)
   t90 = (v6005 ^ v5998)
   t91 = (v6007 | v5980)
   t92 = (v6023 ^ v6021)
   t93 = (v6025 * v6021)
   t94 = (v6036 >> 0x3c)
   t95 = (v6045 >> 0x20)
   t96 = (v6047 >> (zext<64>(extract<7:0>(v6038)) & 0x3f))
   t97 = (v6054 ^ v6032)
   t98 = (v6061 * v6021)
   t99 = (v6068 ^ v5916)
  t100 = (v6079 ^ v6072)
  t101 = (v6081 | v6014)
  t102 = concat(0x0, ((v6128 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v6132)
  t104 = (v5829 ^ v6140)
  t105 = (v6142 * v6140)
  t106 = (v6153 >> 0x3c)
  t107 = (v6162 >> 0x20)
  t108 = (v6164 >> (zext<64>(extract<7:0>(v6155)) & 0x3f))
  t109 = (v6171 ^ v6149)
  t110 = (v6178 * v6140)
  t111 = (v6185 ^ v5916)
  t112 = (v6189 - v4921)
  t113 = (v6196 - v5152)
  t114 = (v6220 - v6101)
  t115 = (v6236 + v6228)
  t116 = (v4921 + v4001)
  t117 = (v6246 + v5788)
  t118 = (v6262 + v6101)
  t119 = (v6278 + v6270)
  t120 = (v6238 * v6133)
  t121 = (v6280 + v6288)
  t122 = (v6361 - v6355)
  t123 = (v6385 | v6099)
  t124 = (v6377 * v6387)
  t125 = (v6394 + v6369)
  t126 = (v6432 - v6430)
  t127 = (v6434 * v6387)
  t128 = (v6442 + v6430)
  t129 = -(v6467)
  t130 = (v6469 * v6387)
  t131 = (v6477 + v6467)
  t132 = (v6504 * v6387)
  t133 = (v6562 - v6547)
  t134 = (v6580 + v6572)
  t135 = (v6582 * v6387)
  t136 = (v6590 + v6570)
  t137 = (v6613 + v4700)
  t138 = (v6615 * v6623)
  t139 = (v6635 - v6625)
  t140 = (v6651 + v6643)
  t141 = (v5730 - v6625)
  t142 = (v6665 - v6661)
  t143 = (v6681 + v6673)
  t144 = (v6625 + v6633)
  t145 = (v6691 + v6661)
  t146 = (v6707 + v6699)
  t147 = (v6742 + v2844)
  t148 = (v6757 - v6749)
  t149 = (v6767 + v6759)
  t150 = (v6777 + v6749)
  t151 = (v6996 * v6623)
  t152 = (v7002 * v6623)
  t153 = (v7008 + v7004)
  t154 = (v7030 + v7022)
  t155 = (v7022 - v7040)
  t156 = (v7052 + v7044)
  t157 = (v7074 + v7066)
  t158 = (v7096 + v7088)
  t159 = (v7088 - v7106)
  t160 = (v7118 + v7110)
  t161 = (v7120 * v6133)
  t162 = (v6998 + v6961)
  t163 = (v7140 + v7040)
  t164 = (v7164 + v7106)
  t165 = (v7172 + v7128)
  t166 = (v7188 + v7180)
  t167 = (v7190 + v6292)
  t168 = extract<63:56>(v2048)
  t169 = extract<55:48>(v2048)
  t170 = extract<47:40>(v2048)
  t171 = extract<39:32>(v2048)
  t172 = extract<31:24>(v2048)
  t173 = extract<23:16>(v2048)
  t174 = extract<15:8>(v2048)
  t175 = extract<63:56>(v2050)
  t176 = extract<55:48>(v2050)
  t177 = extract<47:40>(v2050)
  t178 = extract<39:32>(v2050)
  t179 = extract<31:24>(v2050)
  t180 = extract<23:16>(v2050)
  t181 = extract<15:8>(v2050)
  t182 = extract<63:56>(v2054)
  t183 = extract<55:48>(v2054)
  t184 = extract<47:40>(v2054)
  t185 = extract<39:32>(v2054)
  t186 = extract<31:24>(v2054)
  t187 = extract<23:16>(v2054)
  t188 = extract<15:8>(v2054)
  t189 = extract<63:56>(v2058)
  t190 = extract<55:48>(v2058)
  t191 = extract<47:40>(v2058)
  t192 = extract<39:32>(v2058)
  t193 = extract<31:24>(v2058)
  t194 = extract<23:16>(v2058)
  t195 = extract<15:8>(v2058)
  t196 = extract<63:56>(v2056)
  t197 = extract<55:48>(v2056)
  t198 = extract<47:40>(v2056)
  t199 = extract<39:32>(v2056)
  t200 = extract<31:24>(v2056)
  t201 = extract<23:16>(v2056)
  t202 = extract<15:8>(v2056)
  t203 = extract<63:56>(v2051)
  t204 = extract<55:48>(v2051)
  t205 = extract<47:40>(v2051)
  t206 = extract<39:32>(v2051)
  t207 = extract<31:24>(v2051)
  t208 = extract<23:16>(v2051)
  t209 = extract<15:8>(v2051)
  t210 = extract<63:56>(v2053)
  t211 = extract<55:48>(v2053)
  t212 = extract<47:40>(v2053)
  t213 = extract<39:32>(v2053)
  t214 = extract<31:24>(v2053)
  t215 = extract<23:16>(v2053)
  t216 = extract<15:8>(v2053)
  t217 = extract<63:56>(v2055)
  t218 = extract<55:48>(v2055)
  t219 = extract<47:40>(v2055)
  t220 = extract<39:32>(v2055)
  t221 = extract<31:24>(v2055)
  t222 = extract<23:16>(v2055)
  t223 = extract<15:8>(v2055)
  t224 = extract<63:56>(v2057)
  t225 = extract<55:48>(v2057)
  t226 = extract<47:40>(v2057)
  t227 = extract<39:32>(v2057)
  t228 = extract<31:24>(v2057)
  t229 = extract<23:16>(v2057)
  t230 = extract<15:8>(v2057)
  t231 = extract<63:56>(v2403)
  t232 = extract<55:48>(v2403)
  t233 = extract<47:40>(v2403)
  t234 = extract<39:32>(v2403)
  t235 = extract<31:24>(v2403)
  t236 = extract<23:16>(v2403)
  t237 = extract<15:8>(v2403)
  t238 = extract<63:56>(v2059)
  t239 = extract<55:48>(v2059)
  t240 = extract<47:40>(v2059)
  t241 = extract<39:32>(v2059)
  t242 = extract<31:24>(v2059)
  t243 = extract<23:16>(v2059)
  t244 = extract<15:8>(v2059)
  t245 = extract<63:56>(v2049)
  t246 = extract<55:48>(v2049)
  t247 = extract<47:40>(v2049)
  t248 = extract<39:32>(v2049)
  t249 = extract<31:24>(v2049)
  t250 = extract<23:16>(v2049)
  t251 = extract<15:8>(v2049)
  t252 = extract<63:56>(v2844)
  t253 = extract<55:48>(v2844)
  t254 = extract<47:40>(v2844)
  t255 = extract<39:32>(v2844)
  t256 = extract<31:24>(v2844)
  t257 = extract<23:16>(v2844)
  t258 = extract<15:8>(v2844)
  t259 = extract<63:56>(v4014)
  t260 = extract<55:48>(v4014)
  t261 = extract<47:40>(v4014)
  t262 = extract<39:32>(v4014)
  t263 = extract<31:24>(v4014)
  t264 = extract<23:16>(v4014)
  t265 = extract<15:8>(v4014)
  t266 = extract<63:56>(v4027)
  t267 = extract<55:48>(v4027)
  t268 = extract<47:40>(v4027)
  t269 = extract<39:32>(v4027)
  t270 = extract<31:24>(v4027)
  t271 = extract<23:16>(v4027)
  t272 = extract<15:8>(v4027)
  t273 = extract<63:56>(v4040)
  t274 = extract<55:48>(v4040)
  t275 = extract<47:40>(v4040)
  t276 = extract<39:32>(v4040)
  t277 = extract<31:24>(v4040)
  t278 = extract<23:16>(v4040)
  t279 = extract<15:8>(v4040)
  t280 = extract<63:56>(v4053)
  t281 = extract<55:48>(v4053)
  t282 = extract<47:40>(v4053)
  t283 = extract<39:32>(v4053)
  t284 = extract<31:24>(v4053)
  t285 = extract<23:16>(v4053)
  t286 = extract<15:8>(v4053)
  t287 = extract<63:56>(v4079)
  t288 = extract<55:48>(v4079)
  t289 = extract<47:40>(v4079)
  t290 = extract<39:32>(v4079)
  t291 = extract<31:24>(v4079)
  t292 = extract<23:16>(v4079)
  t293 = extract<15:8>(v4079)
  t294 = extract<63:56>(v4092)
  t295 = extract<55:48>(v4092)
  t296 = extract<47:40>(v4092)
  t297 = extract<39:32>(v4092)
  t298 = extract<31:24>(v4092)
  t299 = extract<23:16>(v4092)
  t300 = extract<15:8>(v4092)
  t301 = extract<63:56>(v4105)
  t302 = extract<55:48>(v4105)
  t303 = extract<47:40>(v4105)
  t304 = extract<39:32>(v4105)
  t305 = extract<31:24>(v4105)
  t306 = extract<23:16>(v4105)
  t307 = extract<15:8>(v4105)
  t308 = extract<63:56>(v3521)
  t309 = extract<55:48>(v3521)
  t310 = extract<47:40>(v3521)
  t311 = extract<39:32>(v3521)
  t312 = extract<31:24>(v3521)
  t313 = extract<23:16>(v3521)
  t314 = extract<15:8>(v3521)
  t315 = extract<63:56>(v4700)
  t316 = extract<55:48>(v4700)
  t317 = extract<47:40>(v4700)
  t318 = extract<39:32>(v4700)
  t319 = extract<31:24>(v4700)
  t320 = extract<23:16>(v4700)
  t321 = extract<15:8>(v4700)
  t322 = (v4795 - v4802)
  t323 = (extract<31:0>(v4814) & extract<31:0>(v4742))
  t324 = extract<63:56>(v4817)
  t325 = extract<55:48>(v4817)
  t326 = extract<47:40>(v4817)
  t327 = extract<39:32>(v4817)
  t328 = extract<31:24>(v4816)
  t329 = extract<23:16>(v4816)
  t330 = extract<15:8>(v4816)
  t331 = extract<63:56>(v5152)
  t332 = extract<55:48>(v5152)
  t333 = extract<47:40>(v5152)
  t334 = extract<39:32>(v5152)
  t335 = extract<31:24>(v5152)
  t336 = extract<23:16>(v5152)
  t337 = extract<15:8>(v5152)
  t338 = extract<63:56>(v5788)
  t339 = extract<55:48>(v5788)
  t340 = extract<47:40>(v5788)
  t341 = extract<39:32>(v5788)
  t342 = extract<31:24>(v5788)
  t343 = extract<23:16>(v5788)
  t344 = extract<15:8>(v5788)
  t345 = (extract<31:0>(v6130) & 0x1)
  t346 = extract<63:56>(v6292)
  t347 = extract<55:48>(v6292)
  t348 = extract<47:40>(v6292)
  t349 = extract<39:32>(v6292)
  t350 = extract<31:24>(v6292)
  t351 = extract<23:16>(v6292)
  t352 = extract<15:8>(v6292)
  t353 = extract<63:56>(v6398)
  t354 = extract<55:48>(v6398)
  t355 = extract<47:40>(v6398)
  t356 = extract<39:32>(v6398)
  t357 = extract<31:24>(v6398)
  t358 = extract<23:16>(v6398)
  t359 = extract<15:8>(v6398)
  t360 = extract<63:56>(v6446)
  t361 = extract<55:48>(v6446)
  t362 = extract<47:40>(v6446)
  t363 = extract<39:32>(v6446)
  t364 = extract<31:24>(v6446)
  t365 = extract<23:16>(v6446)
  t366 = extract<15:8>(v6446)
  t367 = extract<63:56>(v6481)
  t368 = extract<55:48>(v6481)
  t369 = extract<47:40>(v6481)
  t370 = extract<39:32>(v6481)
  t371 = extract<31:24>(v6481)
  t372 = extract<23:16>(v6481)
  t373 = extract<15:8>(v6481)
  t374 = extract<63:56>(v6516)
  t375 = extract<55:48>(v6516)
  t376 = extract<47:40>(v6516)
  t377 = extract<39:32>(v6516)
  t378 = extract<31:24>(v6516)
  t379 = extract<23:16>(v6516)
  t380 = extract<15:8>(v6516)
  t381 = extract<63:56>(v6594)
  t382 = extract<55:48>(v6594)
  t383 = extract<47:40>(v6594)
  t384 = extract<39:32>(v6594)
  t385 = extract<31:24>(v6594)
  t386 = extract<23:16>(v6594)
  t387 = extract<15:8>(v6594)
  t388 = extract<63:56>(v6721)
  t389 = extract<55:48>(v6721)
  t390 = extract<47:40>(v6721)
  t391 = extract<39:32>(v6721)
  t392 = extract<31:24>(v6721)
  t393 = extract<23:16>(v6721)
  t394 = extract<15:8>(v6721)
  t395 = extract<63:56>(v6793)
  t396 = extract<55:48>(v6793)
  t397 = extract<47:40>(v6793)
  t398 = extract<39:32>(v6793)
  t399 = extract<31:24>(v6793)
  t400 = extract<23:16>(v6793)
  t401 = extract<15:8>(v6793)
  t402 = extract<7:0>(v7266)
  t403 = (0x2 * extract<7:0>(v7266))
  t404 = (0x3 * extract<7:0>(v7266))
  t405 = (0x4 * extract<7:0>(v7266))
  t406 = (0x5 * extract<7:0>(v7266))
  t407 = (0x6 * extract<7:0>(v7266))
  t408 = (0x7 * extract<7:0>(v7266))
  t409 = (0x8 * extract<7:0>(v7266))
  t410 = (0x9 * extract<7:0>(v7266))
  t411 = (0xa * extract<7:0>(v7266))
  t412 = (0xb * extract<7:0>(v7266))
  t413 = (0xc * extract<7:0>(v7266))
  t414 = (0xd * extract<7:0>(v7266))
  t415 = (0xe * extract<7:0>(v7266))
  t416 = (0xf * extract<7:0>(v7266))
  t417 = (0x10 * extract<7:0>(v7266))
  t418 = (0x11 * extract<7:0>(v7266))
  t419 = (0x12 * extract<7:0>(v7266))
  t420 = (0x13 * extract<7:0>(v7266))
  t421 = (0x14 * extract<7:0>(v7266))
  t422 = (0x15 * extract<7:0>(v7266))
  t423 = (0x16 * extract<7:0>(v7266))
  t424 = (0x17 * extract<7:0>(v7266))
  t425 = (0x18 * extract<7:0>(v7266))
  t426 = (0x19 * extract<7:0>(v7266))
  t427 = (0x1a * extract<7:0>(v7266))
  t428 = (0x1b * extract<7:0>(v7266))
  t429 = (0x1c * extract<7:0>(v7266))
  t430 = (0x1d * extract<7:0>(v7266))
  t431 = (0x1e * extract<7:0>(v7266))
  t432 = (0x1f * extract<7:0>(v7266))
  t433 = (0x20 * extract<7:0>(v7266))
  t434 = (0x21 * extract<7:0>(v7266))
  t435 = (0x22 * extract<7:0>(v7266))
  t436 = (0x23 * extract<7:0>(v7266))
  t437 = (0x24 * extract<7:0>(v7266))
  t438 = (0x25 * extract<7:0>(v7266))
  t439 = (0x26 * extract<7:0>(v7266))
  t440 = (0x27 * extract<7:0>(v7266))
  t441 = (0x28 * extract<7:0>(v7266))
  t442 = (0x29 * extract<7:0>(v7266))
  t443 = (0x2a * extract<7:0>(v7266))
  t444 = (0x2b * extract<7:0>(v7266))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140131dbc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14250a672: mov rbp, rsp
    rbp = v2809;

    // 0x14250a67c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14250a688: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14250a690: mov rbx, qword ptr [r12 + 0x1b0]
    rbx = v2770;

    // 0x14250a6ac: mov rdx, rax
    rdx = v2844;

    // 0x14250a6af: mov r14, rax
    r14 = v2844;

    // 0x14250a6b9: sub rdx, r15
    rdx = t1;

    // 0x14250a6bc: add rcx, rdx
    rcx = t2;

    // 0x14250a6c9: add rax, rcx
    rax = t3;

    // 0x14250a6d8: mov r8, rcx
    r8 = v2900;

    // 0x14250a6db: mov r10, rcx
    r10 = v2900;

    // 0x14250a6de: xor r8, rdi
    r8 = v2902;

    // 0x14250a6e5: mov rcx, r8
    rcx = v2915;

    // 0x14250a6ec: mov rsi, r8
    rsi = v2915;

    // 0x14250a703: mov r9, r10
    r9 = v2906;

    // 0x14250a706: mov r11, r10
    r11 = v2906;

    // 0x14250a709: xor r9, r8
    r9 = v2951;

    // 0x14250a710: mov rcx, r9
    rcx = v2964;

    // 0x14250a717: mov r10, r9
    r10 = v2964;

    // 0x14250a756: mov r8, r11
    r8 = v2955;

    // 0x14250a759: xor r8, rsi
    r8 = v3044;

    // 0x14250a760: mov rcx, r8
    rcx = v3066;

    // 0x14250a767: mov r9, r8
    r9 = v3066;

    // 0x14250a7ac: mov r8, r11
    r8 = v2955;

    // 0x14250a7af: xor r8, rdi
    r8 = v3169;

    // 0x14250a7b6: mov rcx, r8
    rcx = v3180;

    // 0x14250a7bd: mov r9, r8
    r9 = v3180;

    // 0x14250a7fd: mov rsi, rcx
    rsi = v3261;

    // 0x14250a824: add rcx, rdx
    rcx = t4;

    // 0x14250a831: add r11, rcx
    r11 = t5;

    // 0x14250a83b: mov rcx, rdx
    rcx = v3342;

    // 0x14250a83e: mov r9, rdx
    r9 = v3342;

    // 0x14250a844: mov rdx, rcx
    rdx = v3348;

    // 0x14250a847: sub rdx, rax
    rdx = v3356;

    // 0x14250a84a: imul rdx, rdi
    rdx = v3358;

    // 0x14250a856: mov rax, rsi
    rax = v3283;

    // 0x14250a860: mov rdx, rcx
    rdx = v3348;

    // 0x14250a863: sub rdx, r11
    rdx = v3398;

    // 0x14250a866: add r11, r15
    r11 = v2857;

    // 0x14250a869: imul rdx, rdi
    rdx = v3400;

    // 0x14250a892: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14250a89a: mov rdi, rdx
    rdi = v3459;

    // 0x14250a8b4: mov r12, r8
    r12 = v3492;

    // 0x14250a8ce: add r10, r14
    r10 = t6;

    // 0x14250a8d1: add r10, rsi
    r10 = t7;

    // 0x14250a93f: mov r14, rbx
    r14 = v2846;

    // 0x14250a949: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3268;

    // 0x14250a94d: add rdx, r15
    rdx = v2857;

    // 0x14250a958: add r15, rdi
    r15 = v2857;

    // 0x14250a95b: sub rcx, rdi
    rcx = v3348;

    // 0x14250a95e: sub rsi, rdi
    rsi = v3643;

    // 0x14250a961: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3684;

    // 0x14250a97d: mov rsi, rax
    rsi = v3733;

    // 0x14250a980: mov r15, qword ptr [rbp - 0x80]
    r15 = v2831;

    // 0x14250a984: mov rcx, r15
    rcx = v3743;

    // 0x14250a995: mov rax, rcx
    rax = v3747;

    // 0x14250a99b: mov r9, rax
    r9 = v3758;

    // 0x14250a9aa: imul r12, r13
    r12 = v3500;

    // 0x14250a9b2: imul r8, r13
    r8 = v3548;

    // 0x14250a9bd: imul rsi, r13
    rsi = v3741;

    // 0x14250a9ec: mov rdi, rdx
    rdi = v3854;

    // 0x14250a9ef: mov rsi, rax
    rsi = v3853;

    // 0x14250a9f2: add rsi, r9
    rsi = v3763;

    // 0x14250aa25: mov rcx, rsi
    rcx = v3862;

    // 0x14250aa32: mov rax, rsi
    rax = v3862;

    // 0x14250aa4b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2673;

    // 0x14250aa4f: mov r15, qword ptr [rdx]
    r15 = v2710;

    // 0x14250aa56: mov r15, qword ptr [rdx + 8]
    r15 = v2048;

    // 0x14250aa61: mov r15, qword ptr [rdx + 0x30]
    r15 = v2050;

    // 0x14250aa6c: mov r15, qword ptr [rdx + 0x50]
    r15 = v2054;

    // 0x14250aa77: mov r15, qword ptr [rdx + 0x88]
    r15 = v2058;

    // 0x14250aa82: mov r15, qword ptr [rdx + 0xc0]
    r15 = v2390;

    // 0x14250aa8d: mov r15, qword ptr [rdx + 0xe8]
    r15 = v2051;

    // 0x14250aa9b: mov r15, qword ptr [rdx + 0x158]
    r15 = v2059;

    // 0x14250aaa9: mov r15, qword ptr [rdx + 0x170]
    r15 = v2049;

    // 0x14250aab7: mov r15, qword ptr [rdx + 0x198]
    r15 = v2729;

    // 0x14250aac5: mov r15, qword ptr [rdx + 0x1a0]
    r15 = v2742;

    // 0x14250aad3: mov r15, qword ptr [rdx + 0x1a8]
    r15 = v2755;

    // 0x14250aada: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3366;

    // 0x14250aade: mov r12, qword ptr [rbp - 0x48]
    r12 = v3653;

    // 0x14250aaea: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3416;

    // 0x14250ab03: mov r11, qword ptr [rbp - 0x38]
    r11 = v3788;

    // 0x14250ab1e: mov r8, rsi
    r8 = v3862;

    // 0x14250ab82: mov rax, rcx
    rax = v4392;

    // 0x14250aba2: imul rcx, qword ptr [rbp - 0x70]
    rcx = v4430;

    // 0x14250abb4: mov r9, qword ptr [rbp - 0x60]
    r9 = v4053;

    // 0x14250abb8: mov rdi, r9
    rdi = v4462;

    // 0x14250abbb: xor rdi, rsi
    rdi = t8;

    // 0x14250abbe: imul rdi, rsi
    rdi = t9;

    // 0x14250abc2: mov rcx, rdi
    rcx = v4473;

    // 0x14250abc5: shr rcx, 0x3c
    rcx = t10;

    // 0x14250abc9: mov rdx, rdi
    rdx = v4473;

    // 0x14250abcc: shr rdx, 0x20
    rdx = t11;

    // 0x14250abd0: shr rdx, cl
    rdx = t12;

    // 0x14250abdd: mov r10, r9
    r10 = v4462;

    // 0x14250abe0: mov r11, r9
    r11 = v4462;

    // 0x14250abe3: xor r10, r8
    r10 = t13;

    // 0x14250abe6: imul r10, r8
    r10 = t14;

    // 0x14250abea: mov rcx, r10
    rcx = v4515;

    // 0x14250abed: shr rcx, 0x3c
    rcx = t15;

    // 0x14250abf1: mov r9, r10
    r9 = v4515;

    // 0x14250abf4: shr r9, 0x20
    r9 = t16;

    // 0x14250abf8: shr r9, cl
    r9 = t17;

    // 0x14250abfb: xor rdx, rdi
    rdx = t18;

    // 0x14250abfe: imul rdx, rsi
    rdx = t19;

    // 0x14250ac02: xor r9, r10
    r9 = t20;

    // 0x14250ac05: imul r9, r8
    r9 = t21;

    // 0x14250ac13: mov r8, r11
    r8 = v4506;

    // 0x14250ac16: xor r8, rdi
    r8 = t22;

    // 0x14250ac19: imul r8, rdi
    r8 = t23;

    // 0x14250ac1d: mov rcx, r8
    rcx = v4577;

    // 0x14250ac20: shr rcx, 0x3c
    rcx = t24;

    // 0x14250ac24: mov rsi, r8
    rsi = v4577;

    // 0x14250ac27: shr rsi, 0x20
    rsi = t25;

    // 0x14250ac2b: shr rsi, cl
    rsi = t26;

    // 0x14250ac2e: xor rsi, r8
    rsi = t27;

    // 0x14250ac31: imul rsi, rdi
    rsi = t28;

    // 0x14250ac35: xor rsi, rdx
    rsi = t29;

    // 0x14250ac42: mov r8, r11
    r8 = v4506;

    // 0x14250ac45: xor r8, rdi
    r8 = t30;

    // 0x14250ac48: imul r8, rdi
    r8 = t31;

    // 0x14250ac4c: mov rcx, r8
    rcx = v4635;

    // 0x14250ac4f: shr rcx, 0x3c
    rcx = t32;

    // 0x14250ac53: mov r10, r8
    r10 = v4635;

    // 0x14250ac56: shr r10, 0x20
    r10 = t33;

    // 0x14250ac5a: shr r10, cl
    r10 = t34;

    // 0x14250ac67: xor rcx, rsi
    rcx = t35;

    // 0x14250ac6a: xor r10, r8
    r10 = t36;

    // 0x14250ac6d: imul r10, rdi
    r10 = t37;

    // 0x14250ac71: xor r10, rdx
    r10 = t38;

    // 0x14250ac7e: xor r8, r10
    r8 = t39;

    // 0x14250ac81: xor r9, rdx
    r9 = t40;

    // 0x14250ac92: add rsi, r9
    rsi = t41;

    // 0x14250ac97: or r8, rcx
    r8 = t42;

    // 0x14250ac9a: sete dil
    rdi = t43;

    // 0x14250aca8: mov r10, r11
    r10 = v4506;

    // 0x14250acab: xor r10, r8
    r10 = t44;

    // 0x14250acae: imul r10, r8
    r10 = t45;

    // 0x14250acb2: mov rcx, r10
    rcx = v4755;

    // 0x14250acb5: shr rcx, 0x3c
    rcx = t46;

    // 0x14250acb9: mov r11, r10
    r11 = v4755;

    // 0x14250acbc: shr r11, 0x20
    r11 = t47;

    // 0x14250acc0: shr r11, cl
    r11 = t48;

    // 0x14250acc3: xor r11, r10
    r11 = t49;

    // 0x14250acc6: imul r11, r8
    r11 = t50;

    // 0x14250acca: xor r11, rdx
    r11 = t51;

    // 0x14250acdf: sete cl
    rcx = t52;

    // 0x14250ace2: and ecx, edi
    rcx = t53;

    // 0x14250ace4: mov rdi, rcx
    rdi = v4817;

    // 0x14250acf8: mov r9, qword ptr [rbp - 0x18]
    r9 = v2955;

    // 0x14250acfc: xor r9, rdx
    r9 = v4837;

    // 0x14250ad03: mov rcx, r9
    rcx = v4848;

    // 0x14250ad0a: mov r8, r9
    r8 = v4848;

    // 0x14250ad1f: imul rsi, rdi
    rsi = t54;

    // 0x14250ad23: sub r8, rsi
    r8 = t55;

    // 0x14250ad30: add rdi, r8
    rdi = t56;

    // 0x14250ad3b: add rdi, rsi
    rdi = v4895;

    // 0x14250ad48: mov r8, r15
    r8 = v4144;

    // 0x14250ad52: mov rcx, r8
    rcx = v4940;

    // 0x14250ad59: mov rdx, r8
    rdx = v4940;

    // 0x14250ad6d: mov r11, r15
    r11 = v4144;

    // 0x14250ad77: mov rcx, r11
    rcx = v4980;

    // 0x14250ad7e: mov rbx, r11
    rbx = v4980;

    // 0x14250adb0: mov r10, r15
    r10 = v4144;

    // 0x14250adba: mov rcx, r10
    rcx = v5058;

    // 0x14250adc1: mov r11, r10
    r11 = v5058;

    // 0x14250ade2: mov r9, qword ptr [rbp - 0x10]
    r9 = v3302;

    // 0x14250adf7: sub r10, rdi
    r10 = t57;

    // 0x14250ae02: imul r10, r8
    r10 = v5127;

    // 0x14250ae06: mov r13, r10
    r13 = v5148;

    // 0x14250ae1a: mov r10, r15
    r10 = v4144;

    // 0x14250ae24: mov rcx, r10
    rcx = v5174;

    // 0x14250ae2b: mov r11, r10
    r11 = v5174;

    // 0x14250ae35: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3567;

    // 0x14250ae43: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3803;

    // 0x14250ae4e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3704;

    // 0x14250ae52: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3818;

    // 0x14250ae82: mov r10, rcx
    r10 = v5276;

    // 0x14250ae93: mov rsi, r15
    rsi = v4144;

    // 0x14250ae9d: mov rcx, rsi
    rcx = v5307;

    // 0x14250aea4: mov r12, rsi
    r12 = v5307;

    // 0x14250aeb8: mov rax, r12
    rax = v5347;

    // 0x14250aebb: sub rax, rdi
    rax = t58;

    // 0x14250aebe: sub rax, r13
    rax = t59;

    // 0x14250aecb: add rbx, rax
    rbx = t60;

    // 0x14250aed8: mov r8, r15
    r8 = v4144;

    // 0x14250aee2: mov rcx, r8
    rcx = v5393;

    // 0x14250aee9: mov rdx, r8
    rdx = v5393;

    // 0x14250aefd: mov r14, r15
    r14 = v4144;

    // 0x14250af07: mov rcx, r14
    rcx = v5433;

    // 0x14250af0e: mov rax, r14
    rax = v5433;

    // 0x14250af40: mov r8, r15
    r8 = v4144;

    // 0x14250af4a: mov rcx, r8
    rcx = v5511;

    // 0x14250af51: mov r11, r8
    r11 = v5511;

    // 0x14250af89: mov r8, r15
    r8 = v4144;

    // 0x14250af93: mov rcx, r8
    rcx = v5598;

    // 0x14250af9a: mov r11, r8
    r11 = v5598;

    // 0x14250afc9: mov r9, rsi
    r9 = v5661;

    // 0x14250afe1: mov rcx, r15
    rcx = v5690;

    // 0x14250afe8: mov rsi, r15
    rsi = v5690;

    // 0x14250affc: mov rax, rsi
    rax = v5730;

    // 0x14250afff: sub rax, rdi
    rax = t61;

    // 0x14250b009: sub rax, r13
    rax = t62;

    // 0x14250b00c: sub rax, rbx
    rax = v5758;

    // 0x14250b019: add r8, rax
    r8 = t63;

    // 0x14250b020: lea rax, [rbx + r13]
    rax = v5152;

    // 0x14250b028: add rax, rdi
    rax = t64;

    // 0x14250b02b: add rax, r8
    rax = v5801;

    // 0x14250b038: sub r9, rax
    r9 = t65;

    // 0x14250b045: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4040;

    // 0x14250b04c: mov r15, r10
    r15 = v5829;

    // 0x14250b04f: xor r15, r11
    r15 = t66;

    // 0x14250b052: imul r15, r11
    r15 = t67;

    // 0x14250b056: mov rcx, r15
    rcx = v5840;

    // 0x14250b059: shr rcx, 0x3c
    rcx = t68;

    // 0x14250b05d: mov rdx, r15
    rdx = v5840;

    // 0x14250b060: shr rdx, 0x20
    rdx = t69;

    // 0x14250b064: shr rdx, cl
    rdx = t70;

    // 0x14250b067: xor rdx, r15
    rdx = t71;

    // 0x14250b074: mov rax, r10
    rax = v5829;

    // 0x14250b077: xor rax, r13
    rax = t72;

    // 0x14250b07a: imul rax, r13
    rax = t73;

    // 0x14250b07e: mov rcx, rax
    rcx = v5887;

    // 0x14250b081: shr rcx, 0x3c
    rcx = t74;

    // 0x14250b085: mov r15, rax
    r15 = v5887;

    // 0x14250b088: shr r15, 0x20
    r15 = t75;

    // 0x14250b08c: shr r15, cl
    r15 = t76;

    // 0x14250b08f: imul rdx, r11
    rdx = t77;

    // 0x14250b093: xor r15, rax
    r15 = t78;

    // 0x14250b096: imul r15, r13
    r15 = t79;

    // 0x14250b09a: xor r15, rdx
    r15 = t80;

    // 0x14250b0a7: mov r11, r10
    r11 = v5829;

    // 0x14250b0aa: xor r11, rax
    r11 = t81;

    // 0x14250b0ad: imul r11, rax
    r11 = t82;

    // 0x14250b0b1: mov rcx, r11
    rcx = v5949;

    // 0x14250b0b4: shr rcx, 0x3c
    rcx = t83;

    // 0x14250b0b8: mov r13, r11
    r13 = v5949;

    // 0x14250b0bb: shr r13, 0x20
    r13 = t84;

    // 0x14250b0bf: shr r13, cl
    r13 = t85;

    // 0x14250b0cc: xor rcx, r15
    rcx = t86;

    // 0x14250b0cf: xor r13, r11
    r13 = t87;

    // 0x14250b0d2: imul r13, rax
    r13 = t88;

    // 0x14250b0d6: xor r13, rdx
    r13 = t89;

    // 0x14250b0e3: xor r15, r13
    r15 = t90;

    // 0x14250b0e6: or r15, rcx
    r15 = t91;

    // 0x14250b0f3: mov r11, r10
    r11 = v5829;

    // 0x14250b0f6: xor r11, rax
    r11 = t92;

    // 0x14250b0f9: imul r11, rax
    r11 = t93;

    // 0x14250b0fd: mov rcx, r11
    rcx = v6032;

    // 0x14250b100: shr rcx, 0x3c
    rcx = t94;

    // 0x14250b104: mov r13, r11
    r13 = v6032;

    // 0x14250b107: shr r13, 0x20
    r13 = t95;

    // 0x14250b10b: shr r13, cl
    r13 = t96;

    // 0x14250b10e: xor r13, r11
    r13 = t97;

    // 0x14250b111: imul r13, rax
    r13 = t98;

    // 0x14250b115: xor r13, rdx
    r13 = t99;

    // 0x14250b122: xor rax, r13
    rax = t100;

    // 0x14250b125: mov r14, qword ptr [rbp - 0x70]
    r14 = v3448;

    // 0x14250b133: imul r9, r13
    r9 = v5819;

    // 0x14250b13e: or rax, r15
    rax = t101;

    // 0x14250b141: sete r11b
    r11 = t102;

    // 0x14250b145: and r11d, r14d
    r11 = t103;

    // 0x14250b152: xor r10, rax
    r10 = t104;

    // 0x14250b155: imul r10, rax
    r10 = t105;

    // 0x14250b159: mov rcx, r10
    rcx = v6149;

    // 0x14250b15c: shr rcx, 0x3c
    rcx = t106;

    // 0x14250b160: mov r15, r10
    r15 = v6149;

    // 0x14250b163: shr r15, 0x20
    r15 = t107;

    // 0x14250b167: shr r15, cl
    r15 = t108;

    // 0x14250b16a: xor r15, r10
    r15 = t109;

    // 0x14250b16d: imul r15, rax
    r15 = t110;

    // 0x14250b171: xor r15, rdx
    r15 = t111;

    // 0x14250b174: sub r15, rdi
    r15 = t112;

    // 0x14250b177: sub r15, qword ptr [rbp - 0xa0]
    r15 = t113;

    // 0x14250b17e: sub r15, rbx
    r15 = v6204;

    // 0x14250b181: sub r15, r8
    r15 = v6212;

    // 0x14250b184: sub r15, r9
    r15 = t114;

    // 0x14250b191: add rcx, r15
    rcx = t115;

    // 0x14250b194: add rdi, qword ptr [rbp - 0x68]
    rdi = t116;

    // 0x14250b198: add rdi, qword ptr [rbp - 0x28]
    rdi = t117;

    // 0x14250b19c: add rdi, r8
    rdi = v6254;

    // 0x14250b19f: add rdi, r9
    rdi = t118;

    // 0x14250b1ac: add rax, rdi
    rax = t119;

    // 0x14250b1af: imul rcx, r11
    rcx = t120;

    // 0x14250b1b3: add rax, rcx
    rax = t121;

    // 0x14250b1b6: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3140;

    // 0x14250b1c4: mov r8, qword ptr [rbp - 0x110]
    r8 = v3031;

    // 0x14250b1ce: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4014;

    // 0x14250b1d5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4150;

    // 0x14250b1d9: sub rdx, rdi
    rdx = v6318;

    // 0x14250b1dc: mov rcx, qword ptr [rbp - 8]
    rcx = v5276;

    // 0x14250b1e0: or rcx, qword ptr [rbp - 0x18]
    rcx = v5135;

    // 0x14250b1e4: mov r14, qword ptr [rbp - 0x10]
    r14 = v5661;

    // 0x14250b1e8: or r8, r14
    r8 = v6311;

    // 0x14250b1eb: or r8, rcx
    r8 = v6341;

    // 0x14250b1ee: imul rdx, r8
    rdx = v6322;

    // 0x14250b1f2: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4092;

    // 0x14250b1f9: sub r9, rdi
    r9 = v6359;

    // 0x14250b1fc: add rdi, rdx
    rdi = v6355;

    // 0x14250b1ff: sub r9, rdx
    r9 = t122;

    // 0x14250b202: mov rdx, r11
    rdx = v6133;

    // 0x14250b205: or rdx, r13
    rdx = t123;

    // 0x14250b208: imul r9, rdx
    r9 = t124;

    // 0x14250b20c: add r9, rdi
    r9 = t125;

    // 0x14250b20f: mov r15, qword ptr [rbp - 0x78]
    r15 = v2673;

    // 0x14250b21a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4027;

    // 0x14250b221: mov r9, qword ptr [rbp - 0x60]
    r9 = v4053;

    // 0x14250b225: sub r9, rdi
    r9 = t126;

    // 0x14250b228: imul r9, rdx
    r9 = t127;

    // 0x14250b22c: add r9, rdi
    r9 = t128;

    // 0x14250b233: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3567;

    // 0x14250b23a: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4079;

    // 0x14250b241: sub rdi, r9
    rdi = t129;

    // 0x14250b244: imul rdi, rdx
    rdi = t130;

    // 0x14250b248: add rdi, r9
    rdi = t131;

    // 0x14250b252: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2831;

    // 0x14250b256: mov r9, qword ptr [rbp - 0x40]
    r9 = v4392;

    // 0x14250b25a: sub r9, rdi
    r9 = v6502;

    // 0x14250b25d: imul r9, rdx
    r9 = t132;

    // 0x14250b261: add r9, rdi
    r9 = v6512;

    // 0x14250b26b: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4105;

    // 0x14250b272: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4165;

    // 0x14250b276: sub r9, rbx
    r9 = v6535;

    // 0x14250b279: imul r9, r8
    r9 = v6539;

    // 0x14250b287: mov r10, qword ptr [rbp - 0x58]
    r10 = v2846;

    // 0x14250b28e: sub rdi, rbx
    rdi = v6555;

    // 0x14250b291: lea r8, [r9 + rbx]
    r8 = v6547;

    // 0x14250b295: sub rdi, r9
    rdi = t133;

    // 0x14250b2a2: add r9, rdi
    r9 = t134;

    // 0x14250b2a5: imul r9, rdx
    r9 = t135;

    // 0x14250b2a9: add r9, r8
    r9 = t136;

    // 0x14250b2bd: add rdx, qword ptr [rbp - 0x38]
    rdx = t137;

    // 0x14250b2c1: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4817;

    // 0x14250b2c8: imul rdx, r13
    rdx = t138;

    // 0x14250b2cc: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v4118;

    // 0x14250b2d3: mov rdi, rbx
    rdi = v6629;

    // 0x14250b2d6: mov r9, qword ptr [rbp - 0x68]
    r9 = v4001;

    // 0x14250b2dd: sub rdi, rdx
    rdi = t139;

    // 0x14250b2ea: add r8, rdi
    r8 = t140;

    // 0x14250b2ed: imul r8, rcx
    r8 = v6653;

    // 0x14250b2f1: sub rsi, rdx
    rsi = t141;

    // 0x14250b2f4: sub rsi, r8
    rsi = t142;

    // 0x14250b301: add rcx, rsi
    rcx = t143;

    // 0x14250b304: add rdx, r9
    rdx = t144;

    // 0x14250b307: add rdx, r8
    rdx = t145;

    // 0x14250b314: add rsi, rdx
    rsi = t146;

    // 0x14250b31b: add rsi, rcx
    rsi = v6709;

    // 0x14250b332: add rcx, qword ptr [rbp - 0x108]
    rcx = t147;

    // 0x14250b339: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4131;

    // 0x14250b340: sub rsi, rcx
    rsi = t148;

    // 0x14250b34d: add rdx, rsi
    rdx = t149;

    // 0x14250b35a: add rsi, rcx
    rsi = t150;

    // 0x14250b35d: mov r10, qword ptr [rbp - 8]
    r10 = v5276;

    // 0x14250b365: add rsi, rdx
    rsi = v6779;

    // 0x14250b374: mov r8, rbx
    r8 = v6629;

    // 0x14250b377: mov rdx, rbx
    rdx = v6629;

    // 0x14250b391: add rdx, rbx
    rdx = v6629;

    // 0x14250b3be: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4066;

    // 0x14250b3d2: mov rsi, r9
    rsi = v6633;

    // 0x14250b3d8: mov r12, rdx
    r12 = v6931;

    // 0x14250b3ec: add rdx, rcx
    rdx = v6965;

    // 0x14250b400: imul rcx, r13
    rcx = t151;

    // 0x14250b40e: imul rsi, r13
    rsi = t152;

    // 0x14250b41c: add rdx, rsi
    rdx = t153;

    // 0x14250b427: sub rsi, rdx
    rsi = v7004;

    // 0x14250b434: add rdi, rsi
    rdi = t154;

    // 0x14250b437: imul rdi, qword ptr [rbp - 0x18]
    rdi = v7032;

    // 0x14250b43c: sub rsi, rdi
    rsi = t155;

    // 0x14250b449: add r8, rsi
    r8 = t156;

    // 0x14250b450: sub rsi, r8
    rsi = v7044;

    // 0x14250b45d: add r9, rsi
    r9 = t157;

    // 0x14250b464: sub rsi, r9
    rsi = v7066;

    // 0x14250b471: add r10, rsi
    r10 = t158;

    // 0x14250b474: imul r10, qword ptr [rbp - 0x30]
    r10 = v7098;

    // 0x14250b479: sub rsi, r10
    rsi = t159;

    // 0x14250b486: add rbx, rsi
    rbx = t160;

    // 0x14250b489: imul rbx, r11
    rbx = t161;

    // 0x14250b48d: add rcx, r12
    rcx = t162;

    // 0x14250b490: add rcx, rdx
    rcx = v7132;

    // 0x14250b493: add rcx, rdi
    rcx = t163;

    // 0x14250b496: add rcx, r8
    rcx = v7148;

    // 0x14250b499: add rcx, r9
    rcx = v7156;

    // 0x14250b49c: add rcx, r10
    rcx = t164;

    // 0x14250b49f: add rcx, rbx
    rcx = t165;

    // 0x14250b4ac: add rdx, rcx
    rdx = t166;

    // 0x14250b4af: add rdx, rax
    rdx = t167;

    // 0x14250b4b2: mov r12, r15
    r12 = v6406;

    // 0x14250b4bc: pop rbp
    rbp = v2057;

    // 0x140394dc4: mov rsp, r12
    rsp = v7206;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6398;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6446;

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
    r9 = v6481;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6516;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6594;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140394dd4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t168;
    *(uint8_t*)0x7fff001fee4e = t169;
    *(uint8_t*)0x7fff001fee4d = t170;
    *(uint8_t*)0x7fff001fee4c = t171;
    *(uint8_t*)0x7fff001fee4b = t172;
    *(uint8_t*)0x7fff001fee4a = t173;
    *(uint8_t*)0x7fff001fee49 = t174;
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
    *(uint8_t*)0x7fff001fee77 = t175;
    *(uint8_t*)0x7fff001fee76 = t176;
    *(uint8_t*)0x7fff001fee75 = t177;
    *(uint8_t*)0x7fff001fee74 = t178;
    *(uint8_t*)0x7fff001fee73 = t179;
    *(uint8_t*)0x7fff001fee72 = t180;
    *(uint8_t*)0x7fff001fee71 = t181;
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
    *(uint8_t*)0x7fff001fee97 = t182;
    *(uint8_t*)0x7fff001fee96 = t183;
    *(uint8_t*)0x7fff001fee95 = t184;
    *(uint8_t*)0x7fff001fee94 = t185;
    *(uint8_t*)0x7fff001fee93 = t186;
    *(uint8_t*)0x7fff001fee92 = t187;
    *(uint8_t*)0x7fff001fee91 = t188;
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
    *(uint8_t*)0x7fff001feecf = t189;
    *(uint8_t*)0x7fff001feece = t190;
    *(uint8_t*)0x7fff001feecd = t191;
    *(uint8_t*)0x7fff001feecc = t192;
    *(uint8_t*)0x7fff001feecb = t193;
    *(uint8_t*)0x7fff001feeca = t194;
    *(uint8_t*)0x7fff001feec9 = t195;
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
    *(uint8_t*)0x7fff001fee27 = t196;
    *(uint8_t*)0x7fff001fee26 = t197;
    *(uint8_t*)0x7fff001fee25 = t198;
    *(uint8_t*)0x7fff001fee24 = t199;
    *(uint8_t*)0x7fff001fee23 = t200;
    *(uint8_t*)0x7fff001fee22 = t201;
    *(uint8_t*)0x7fff001fee21 = t202;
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
    *(uint8_t*)0x7fff001fef2f = t203;
    *(uint8_t*)0x7fff001fef2e = t204;
    *(uint8_t*)0x7fff001fef2d = t205;
    *(uint8_t*)0x7fff001fef2c = t206;
    *(uint8_t*)0x7fff001fef2b = t207;
    *(uint8_t*)0x7fff001fef2a = t208;
    *(uint8_t*)0x7fff001fef29 = t209;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t210;
    *(uint8_t*)0x7fff001fef3e = t211;
    *(uint8_t*)0x7fff001fef3d = t212;
    *(uint8_t*)0x7fff001fef3c = t213;
    *(uint8_t*)0x7fff001fef3b = t214;
    *(uint8_t*)0x7fff001fef3a = t215;
    *(uint8_t*)0x7fff001fef39 = t216;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t217;
    *(uint8_t*)0x7fff001fef46 = t218;
    *(uint8_t*)0x7fff001fef45 = t219;
    *(uint8_t*)0x7fff001fef44 = t220;
    *(uint8_t*)0x7fff001fef43 = t221;
    *(uint8_t*)0x7fff001fef42 = t222;
    *(uint8_t*)0x7fff001fef41 = t223;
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
    *(uint8_t*)0x7fff001fef67 = t224;
    *(uint8_t*)0x7fff001fef66 = t225;
    *(uint8_t*)0x7fff001fef65 = t226;
    *(uint8_t*)0x7fff001fef64 = t227;
    *(uint8_t*)0x7fff001fef63 = t228;
    *(uint8_t*)0x7fff001fef62 = t229;
    *(uint8_t*)0x7fff001fef61 = t230;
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
    *(uint8_t*)0x7fff001fef97 = t231;
    *(uint8_t*)0x7fff001fef96 = t232;
    *(uint8_t*)0x7fff001fef95 = t233;
    *(uint8_t*)0x7fff001fef94 = t234;
    *(uint8_t*)0x7fff001fef93 = t235;
    *(uint8_t*)0x7fff001fef92 = t236;
    *(uint8_t*)0x7fff001fef91 = t237;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t238;
    *(uint8_t*)0x7fff001fef9e = t239;
    *(uint8_t*)0x7fff001fef9d = t240;
    *(uint8_t*)0x7fff001fef9c = t241;
    *(uint8_t*)0x7fff001fef9b = t242;
    *(uint8_t*)0x7fff001fef9a = t243;
    *(uint8_t*)0x7fff001fef99 = t244;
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
    *(uint8_t*)0x7fff001fefb7 = t245;
    *(uint8_t*)0x7fff001fefb6 = t246;
    *(uint8_t*)0x7fff001fefb5 = t247;
    *(uint8_t*)0x7fff001fefb4 = t248;
    *(uint8_t*)0x7fff001fefb3 = t249;
    *(uint8_t*)0x7fff001fefb2 = t250;
    *(uint8_t*)0x7fff001fefb1 = t251;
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

    // 0x1403fbccd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140131dcd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140131ddb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140131ded: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140131dff: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x140131e14: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x14250a671: push rbp
    *(uint8_t*)0x7fff001fee37 = t224;
    *(uint8_t*)0x7fff001fee36 = t225;
    *(uint8_t*)0x7fff001fee35 = t226;
    *(uint8_t*)0x7fff001fee34 = t227;
    *(uint8_t*)0x7fff001fee33 = t228;
    *(uint8_t*)0x7fff001fee32 = t229;
    *(uint8_t*)0x7fff001fee31 = t230;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14250a684: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x14250a6b2: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t252;
    *(uint8_t*)0x7fff001fed2e = t253;
    *(uint8_t*)0x7fff001fed2d = t254;
    *(uint8_t*)0x7fff001fed2c = t255;
    *(uint8_t*)0x7fff001fed2b = t256;
    *(uint8_t*)0x7fff001fed2a = t257;
    *(uint8_t*)0x7fff001fed29 = t258;
    *(uint64_t*)0x7fff001fed28 = v2844;

    // 0x14250a741: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3031;

    // 0x14250a752: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2955;

    // 0x14250a77b: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3004;

    // 0x14250a792: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3140;

    // 0x14250a7dd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2b830c00b29afe7;

    // 0x14250a7e4: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3244;

    // 0x14250a7f9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3268;

    // 0x14250a80c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9c84f0f6f2cad5a6;

    // 0x14250a813: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3302;

    // 0x14250a84e: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3366;

    // 0x14250a859: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3283;

    // 0x14250a86d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3416;

    // 0x14250a87e: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x50cb344d7aba3eaa;

    // 0x14250a8a3: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14250a90b: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3567;

    // 0x14250a942: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0xf2;
    *(uint8_t*)0x7fff001fedde = 0x57;
    *(uint8_t*)0x7fff001feddd = 0xbd;
    *(uint8_t*)0x7fff001feddc = 0xaf;
    *(uint8_t*)0x7fff001feddb = 0x7;
    *(uint8_t*)0x7fff001fedda = 0x44;
    *(uint8_t*)0x7fff001fedd9 = 0x56;
    *(uint64_t*)0x7fff001fedd8 = v2846;

    // 0x14250a950: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3653;

    // 0x14250a969: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3704;

    // 0x14250a9a6: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3448;

    // 0x14250a9ae: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v3788;

    // 0x14250a9b6: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x2;
    *(uint64_t*)0x7fff001fed88 = v3803;

    // 0x14250a9c1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3818;

    // 0x14250aa41: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250aa48: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x2ecdb7f7;

    // 0x14250aa52: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x97;
    *(uint8_t*)0x7fff001fedce = 0x88;
    *(uint8_t*)0x7fff001fedcd = 0x25;
    *(uint8_t*)0x7fff001fedcc = 0x7d;
    *(uint8_t*)0x7fff001fedcb = 0x66;
    *(uint8_t*)0x7fff001fedca = 0xe0;
    *(uint8_t*)0x7fff001fedc9 = 0x54;
    *(uint64_t*)0x7fff001fedc8 = v4001;

    // 0x14250aa5a: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t259;
    *(uint8_t*)0x7fff001fed76 = t260;
    *(uint8_t*)0x7fff001fed75 = t261;
    *(uint8_t*)0x7fff001fed74 = t262;
    *(uint8_t*)0x7fff001fed73 = t263;
    *(uint8_t*)0x7fff001fed72 = t264;
    *(uint8_t*)0x7fff001fed71 = t265;
    *(uint64_t*)0x7fff001fed70 = v4014;

    // 0x14250aa65: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t266;
    *(uint8_t*)0x7fff001fed66 = t267;
    *(uint8_t*)0x7fff001fed65 = t268;
    *(uint8_t*)0x7fff001fed64 = t269;
    *(uint8_t*)0x7fff001fed63 = t270;
    *(uint8_t*)0x7fff001fed62 = t271;
    *(uint8_t*)0x7fff001fed61 = t272;
    *(uint64_t*)0x7fff001fed60 = v4027;

    // 0x14250aa70: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t273;
    *(uint8_t*)0x7fff001fed7e = t274;
    *(uint8_t*)0x7fff001fed7d = t275;
    *(uint8_t*)0x7fff001fed7c = t276;
    *(uint8_t*)0x7fff001fed7b = t277;
    *(uint8_t*)0x7fff001fed7a = t278;
    *(uint8_t*)0x7fff001fed79 = t279;
    *(uint64_t*)0x7fff001fed78 = v4040;

    // 0x14250aa7e: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t280;
    *(uint8_t*)0x7fff001fedd6 = t281;
    *(uint8_t*)0x7fff001fedd5 = t282;
    *(uint8_t*)0x7fff001fedd4 = t283;
    *(uint8_t*)0x7fff001fedd3 = t284;
    *(uint8_t*)0x7fff001fedd2 = t285;
    *(uint8_t*)0x7fff001fedd1 = t286;
    *(uint64_t*)0x7fff001fedd0 = v4053;

    // 0x14250aa89: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v4066;

    // 0x14250aa94: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t287;
    *(uint8_t*)0x7fff001fed5e = t288;
    *(uint8_t*)0x7fff001fed5d = t289;
    *(uint8_t*)0x7fff001fed5c = t290;
    *(uint8_t*)0x7fff001fed5b = t291;
    *(uint8_t*)0x7fff001fed5a = t292;
    *(uint8_t*)0x7fff001fed59 = t293;
    *(uint64_t*)0x7fff001fed58 = v4079;

    // 0x14250aaa2: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t294;
    *(uint8_t*)0x7fff001fed6e = t295;
    *(uint8_t*)0x7fff001fed6d = t296;
    *(uint8_t*)0x7fff001fed6c = t297;
    *(uint8_t*)0x7fff001fed6b = t298;
    *(uint8_t*)0x7fff001fed6a = t299;
    *(uint8_t*)0x7fff001fed69 = t300;
    *(uint64_t*)0x7fff001fed68 = v4092;

    // 0x14250aab0: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t301;
    *(uint8_t*)0x7fff001fed56 = t302;
    *(uint8_t*)0x7fff001fed55 = t303;
    *(uint8_t*)0x7fff001fed54 = t304;
    *(uint8_t*)0x7fff001fed53 = t305;
    *(uint8_t*)0x7fff001fed52 = t306;
    *(uint8_t*)0x7fff001fed51 = t307;
    *(uint64_t*)0x7fff001fed50 = v4105;

    // 0x14250aabe: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0xd7;
    *(uint8_t*)0x7fff001fed4e = 0x75;
    *(uint8_t*)0x7fff001fed4d = 0xc7;
    *(uint8_t*)0x7fff001fed4c = 0xc3;
    *(uint8_t*)0x7fff001fed4b = 0x39;
    *(uint8_t*)0x7fff001fed4a = 0x7e;
    *(uint8_t*)0x7fff001fed49 = 0xe2;
    *(uint64_t*)0x7fff001fed48 = v4118;

    // 0x14250aacc: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x55;
    *(uint8_t*)0x7fff001fed46 = 0xb6;
    *(uint8_t*)0x7fff001fed45 = 0x6c;
    *(uint8_t*)0x7fff001fed44 = 0xc0;
    *(uint8_t*)0x7fff001fed43 = 0x9b;
    *(uint8_t*)0x7fff001fed42 = 0xde;
    *(uint8_t*)0x7fff001fed41 = 0x53;
    *(uint64_t*)0x7fff001fed40 = v4131;

    // 0x14250aae6: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4150;

    // 0x14250aaf2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4165;

    // 0x14250ab07: mov qword ptr [r11 + rdx], r10
    *(uint8_t*)0x7fff001ff027 = t308;
    *(uint8_t*)0x7fff001ff026 = t309;
    *(uint8_t*)0x7fff001ff025 = t310;
    *(uint8_t*)0x7fff001ff024 = t311;
    *(uint8_t*)0x7fff001ff023 = t312;
    *(uint8_t*)0x7fff001ff022 = t313;
    *(uint8_t*)0x7fff001ff021 = t314;
    *(uint64_t*)0x7fff001ff020 = v3521;

    // 0x14250ab39: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250ab43: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250ab54: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x8eb39e4;

    // 0x14250ab7a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x92;
    *(uint8_t*)0x7fff001fedf6 = 0x3a;
    *(uint8_t*)0x7fff001fedf5 = 0xce;
    *(uint8_t*)0x7fff001fedf4 = 0x79;
    *(uint8_t*)0x7fff001fedf3 = 0x2e;
    *(uint8_t*)0x7fff001fedf2 = 0xcd;
    *(uint8_t*)0x7fff001fedf1 = 0xb7;
    *(uint64_t*)0x7fff001fedf0 = v4392;

    // 0x14250ac84: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t315;
    *(uint8_t*)0x7fff001fedfe = t316;
    *(uint8_t*)0x7fff001fedfd = t317;
    *(uint8_t*)0x7fff001fedfc = t318;
    *(uint8_t*)0x7fff001fedfb = t319;
    *(uint8_t*)0x7fff001fedfa = t320;
    *(uint8_t*)0x7fff001fedf9 = t321;
    *(uint64_t*)0x7fff001fedf8 = v4700;

    // 0x14250acd7: cmp r11, rcx
    *(bytes<0>*)<sym> = t322;

    // 0x14250ace2: and ecx, edi
    *(bytes<0>*)<sym> = t323;

    // 0x14250ace7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t324;
    *(uint8_t*)0x7fff001fed86 = t325;
    *(uint8_t*)0x7fff001fed85 = t326;
    *(uint8_t*)0x7fff001fed84 = t327;
    *(uint8_t*)0x7fff001fed83 = t328;
    *(uint8_t*)0x7fff001fed82 = t329;
    *(uint8_t*)0x7fff001fed81 = t330;
    *(uint64_t*)0x7fff001fed80 = v4817;

    // 0x14250adfe: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5135;

    // 0x14250ae4a: mov qword ptr [r14 + rbx], rcx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v5203;

    // 0x14250ae56: mov qword ptr [rbx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x92;
    *(uint8_t*)0x7fff001ff00e = 0x3a;
    *(uint8_t*)0x7fff001ff00d = 0xce;
    *(uint8_t*)0x7fff001ff00c = 0x79;
    *(uint8_t*)0x7fff001ff00b = 0x2e;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0xb7;
    *(uint64_t*)0x7fff001ff008 = v4452;

    // 0x14250ae71: cmp r11, rax
    *(bytes<0>*)<sym> = 0x130dc606b84c4b4f;

    // 0x14250ae85: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5276;

    // 0x14250afb8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa23c679425f51370;

    // 0x14250afcc: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5661;

    // 0x14250b002: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t331;
    *(uint8_t*)0x7fff001fed96 = t332;
    *(uint8_t*)0x7fff001fed95 = t333;
    *(uint8_t*)0x7fff001fed94 = t334;
    *(uint8_t*)0x7fff001fed93 = t335;
    *(uint8_t*)0x7fff001fed92 = t336;
    *(uint8_t*)0x7fff001fed91 = t337;
    *(uint64_t*)0x7fff001fed90 = v5152;

    // 0x14250b024: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t338;
    *(uint8_t*)0x7fff001fee0e = t339;
    *(uint8_t*)0x7fff001fee0d = t340;
    *(uint8_t*)0x7fff001fee0c = t341;
    *(uint8_t*)0x7fff001fee0b = t342;
    *(uint8_t*)0x7fff001fee0a = t343;
    *(uint8_t*)0x7fff001fee09 = t344;
    *(uint64_t*)0x7fff001fee08 = v5788;

    // 0x14250b137: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6099;

    // 0x14250b145: and r11d, r14d
    *(bytes<0>*)<sym> = t345;

    // 0x14250b213: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t346;
    *(uint8_t*)0x7fff001fee46 = t347;
    *(uint8_t*)0x7fff001fee45 = t348;
    *(uint8_t*)0x7fff001fee44 = t349;
    *(uint8_t*)0x7fff001fee43 = t350;
    *(uint8_t*)0x7fff001fee42 = t351;
    *(uint8_t*)0x7fff001fee41 = t352;
    *(uint64_t*)0x7fff001fee40 = v6292;

    // 0x14250b216: mov qword ptr [r15 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t353;
    *(uint8_t*)0x7fff001fee4e = t354;
    *(uint8_t*)0x7fff001fee4d = t355;
    *(uint8_t*)0x7fff001fee4c = t356;
    *(uint8_t*)0x7fff001fee4b = t357;
    *(uint8_t*)0x7fff001fee4a = t358;
    *(uint8_t*)0x7fff001fee49 = t359;
    *(uint64_t*)0x7fff001fee48 = v6398;

    // 0x14250b22f: mov qword ptr [r15 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t360;
    *(uint8_t*)0x7fff001fee76 = t361;
    *(uint8_t*)0x7fff001fee75 = t362;
    *(uint8_t*)0x7fff001fee74 = t363;
    *(uint8_t*)0x7fff001fee73 = t364;
    *(uint8_t*)0x7fff001fee72 = t365;
    *(uint8_t*)0x7fff001fee71 = t366;
    *(uint64_t*)0x7fff001fee70 = v6446;

    // 0x14250b24b: mov qword ptr [r15 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t367;
    *(uint8_t*)0x7fff001fef2e = t368;
    *(uint8_t*)0x7fff001fef2d = t369;
    *(uint8_t*)0x7fff001fef2c = t370;
    *(uint8_t*)0x7fff001fef2b = t371;
    *(uint8_t*)0x7fff001fef2a = t372;
    *(uint8_t*)0x7fff001fef29 = t373;
    *(uint64_t*)0x7fff001fef28 = v6481;

    // 0x14250b264: mov qword ptr [r15 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t374;
    *(uint8_t*)0x7fff001fef36 = t375;
    *(uint8_t*)0x7fff001fef35 = t376;
    *(uint8_t*)0x7fff001fef34 = t377;
    *(uint8_t*)0x7fff001fef33 = t378;
    *(uint8_t*)0x7fff001fef32 = t379;
    *(uint8_t*)0x7fff001fef31 = t380;
    *(uint64_t*)0x7fff001fef30 = v6516;

    // 0x14250b2ac: mov qword ptr [r15 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t381;
    *(uint8_t*)0x7fff001fefb6 = t382;
    *(uint8_t*)0x7fff001fefb5 = t383;
    *(uint8_t*)0x7fff001fefb4 = t384;
    *(uint8_t*)0x7fff001fefb3 = t385;
    *(uint8_t*)0x7fff001fefb2 = t386;
    *(uint8_t*)0x7fff001fefb1 = t387;
    *(uint64_t*)0x7fff001fefb0 = v6594;

    // 0x14250b31e: mov qword ptr [r15 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t388;
    *(uint8_t*)0x7fff001fefde = t389;
    *(uint8_t*)0x7fff001fefdd = t390;
    *(uint8_t*)0x7fff001fefdc = t391;
    *(uint8_t*)0x7fff001fefdb = t392;
    *(uint8_t*)0x7fff001fefda = t393;
    *(uint8_t*)0x7fff001fefd9 = t394;
    *(uint64_t*)0x7fff001fefd8 = v6721;

    // 0x14250b368: mov qword ptr [r15 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t395;
    *(uint8_t*)0x7fff001fefe6 = t396;
    *(uint8_t*)0x7fff001fefe5 = t397;
    *(uint8_t*)0x7fff001fefe4 = t398;
    *(uint8_t*)0x7fff001fefe3 = t399;
    *(uint8_t*)0x7fff001fefe2 = t400;
    *(uint8_t*)0x7fff001fefe1 = t401;
    *(uint64_t*)0x7fff001fefe0 = v6793;

    // 0x14250b39f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3397ee2f0;

    // 0x14250b3a9: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250b3b7: mov qword ptr [r15 + 0x1a8], r8
    *(uint8_t*)0x7fff001fefef = 0xd7;
    *(uint8_t*)0x7fff001fefee = 0x75;
    *(uint8_t*)0x7fff001fefed = 0xc7;
    *(uint8_t*)0x7fff001fefec = 0xc3;
    *(uint8_t*)0x7fff001fefeb = 0x39;
    *(uint8_t*)0x7fff001fefea = 0x7e;
    *(uint8_t*)0x7fff001fefe9 = 0xe3;
    *(uint64_t*)0x7fff001fefe8 = v6913;

    // 0x14250b3ef: mov qword ptr [r15 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x1;
    *(uint8_t*)0x7fff001feff3 = 0x40;
    *(uint8_t*)0x7fff001feff2 = 0x40;
    *(uint8_t*)0x7fff001feff1 = 0x33;
    *(uint64_t*)0x7fff001feff0 = v6977;

    // 0x140394dc7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x140394dcc;

    // 0x140394dd4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x4d;
    *(uint64_t*)0x7fff001feff8 = 0x140394dd8;

    // 0x923ace792ecdb7f7: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t402;
    *(uint8_t*)0x923ace792ecdb7f7 = t402;

    // 0x923ace792ecdb7f9: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t403;
    *(uint8_t*)0x923ace792ecdb7f7 = t403;

    // 0x923ace792ecdb7fb: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t404;
    *(uint8_t*)0x923ace792ecdb7f7 = t404;

    // 0x923ace792ecdb7fd: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t405;
    *(uint8_t*)0x923ace792ecdb7f7 = t405;

    // 0x923ace792ecdb7ff: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t406;
    *(uint8_t*)0x923ace792ecdb7f7 = t406;

    // 0x923ace792ecdb801: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t407;
    *(uint8_t*)0x923ace792ecdb7f7 = t407;

    // 0x923ace792ecdb803: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t408;
    *(uint8_t*)0x923ace792ecdb7f7 = t408;

    // 0x923ace792ecdb805: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t409;
    *(uint8_t*)0x923ace792ecdb7f7 = t409;

    // 0x923ace792ecdb807: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t410;
    *(uint8_t*)0x923ace792ecdb7f7 = t410;

    // 0x923ace792ecdb809: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t411;
    *(uint8_t*)0x923ace792ecdb7f7 = t411;

    // 0x923ace792ecdb80b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t412;
    *(uint8_t*)0x923ace792ecdb7f7 = t412;

    // 0x923ace792ecdb80d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t413;
    *(uint8_t*)0x923ace792ecdb7f7 = t413;

    // 0x923ace792ecdb80f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t414;
    *(uint8_t*)0x923ace792ecdb7f7 = t414;

    // 0x923ace792ecdb811: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t415;
    *(uint8_t*)0x923ace792ecdb7f7 = t415;

    // 0x923ace792ecdb813: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t416;
    *(uint8_t*)0x923ace792ecdb7f7 = t416;

    // 0x923ace792ecdb815: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t417;
    *(uint8_t*)0x923ace792ecdb7f7 = t417;

    // 0x923ace792ecdb817: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t418;
    *(uint8_t*)0x923ace792ecdb7f7 = t418;

    // 0x923ace792ecdb819: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t419;
    *(uint8_t*)0x923ace792ecdb7f7 = t419;

    // 0x923ace792ecdb81b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t420;
    *(uint8_t*)0x923ace792ecdb7f7 = t420;

    // 0x923ace792ecdb81d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t421;
    *(uint8_t*)0x923ace792ecdb7f7 = t421;

    // 0x923ace792ecdb81f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t422;
    *(uint8_t*)0x923ace792ecdb7f7 = t422;

    // 0x923ace792ecdb821: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t423;
    *(uint8_t*)0x923ace792ecdb7f7 = t423;

    // 0x923ace792ecdb823: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t424;
    *(uint8_t*)0x923ace792ecdb7f7 = t424;

    // 0x923ace792ecdb825: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t425;
    *(uint8_t*)0x923ace792ecdb7f7 = t425;

    // 0x923ace792ecdb827: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t426;
    *(uint8_t*)0x923ace792ecdb7f7 = t426;

    // 0x923ace792ecdb829: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t427;
    *(uint8_t*)0x923ace792ecdb7f7 = t427;

    // 0x923ace792ecdb82b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t428;
    *(uint8_t*)0x923ace792ecdb7f7 = t428;

    // 0x923ace792ecdb82d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t429;
    *(uint8_t*)0x923ace792ecdb7f7 = t429;

    // 0x923ace792ecdb82f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t430;
    *(uint8_t*)0x923ace792ecdb7f7 = t430;

    // 0x923ace792ecdb831: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t431;
    *(uint8_t*)0x923ace792ecdb7f7 = t431;

    // 0x923ace792ecdb833: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t432;
    *(uint8_t*)0x923ace792ecdb7f7 = t432;

    // 0x923ace792ecdb835: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t433;
    *(uint8_t*)0x923ace792ecdb7f7 = t433;

    // 0x923ace792ecdb837: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t434;
    *(uint8_t*)0x923ace792ecdb7f7 = t434;

    // 0x923ace792ecdb839: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t435;
    *(uint8_t*)0x923ace792ecdb7f7 = t435;

    // 0x923ace792ecdb83b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t436;
    *(uint8_t*)0x923ace792ecdb7f7 = t436;

    // 0x923ace792ecdb83d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t437;
    *(uint8_t*)0x923ace792ecdb7f7 = t437;

    // 0x923ace792ecdb83f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t438;
    *(uint8_t*)0x923ace792ecdb7f7 = t438;

    // 0x923ace792ecdb841: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t439;
    *(uint8_t*)0x923ace792ecdb7f7 = t439;

    // 0x923ace792ecdb843: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t440;
    *(uint8_t*)0x923ace792ecdb7f7 = t440;

    // 0x923ace792ecdb845: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t441;
    *(uint8_t*)0x923ace792ecdb7f7 = t441;

    // 0x923ace792ecdb847: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t442;
    *(uint8_t*)0x923ace792ecdb7f7 = t442;

    // 0x923ace792ecdb849: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t443;
    *(uint8_t*)0x923ace792ecdb7f7 = t443;

    // 0x923ace792ecdb84b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t444;
    *(uint8_t*)0x923ace792ecdb7f7 = t444;
```
