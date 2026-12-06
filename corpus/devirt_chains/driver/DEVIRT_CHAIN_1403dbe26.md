# Devirtualized pseudocode — chain driver_1403dbe26

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dbe26` |
| seed | `0x474f3af57bb62057` |
| insns_emulated | `3857` |
| expected_insns | `1251` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe5ed4c0f9573548e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1173 |
| raw mem_writes | 6428 |
| stmts after lifting | 2597 |
| constant-only writes before fold | 1323 |
| constant-only writes after fold  | 1323 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 723 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0xe5ed4c0f957340ae
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe5ed4c0f95735490
```

## CSE common sub-expressions

```
    t1 = (v3563 * v3548)
    t2 = (v3532 + v3570)
    t3 = (v3585 - v3542)
    t4 = (v3964 * v3949)
    t5 = (v3983 * v3970)
    t6 = zext<?>(v4034)
    t7 = (v4018 * v3985)
    t8 = extract<127:64>((0x9638d3d81ea4bfe4 * zext<?>(v3985)))
    t9 = zext<?>(v4059)
   t10 = zext<?>(v4070)
   t11 = zext<?>(v4073)
   t12 = zext<?>(v4094)
   t13 = zext<?>(v4097)
   t14 = zext<?>(v4105)
   t15 = zext<?>(v4114)
   t16 = zext<?>(v4123)
   t17 = (v4081 >> 0x1a)
   t18 = (v4041 >> 0x1a)
   t19 = zext<?>(v4145)
   t20 = zext<?>(v4148)
   t21 = concat(0x0, (((~(v4169) & ~(v4173)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v4177)
   t23 = zext<?>(v4186)
   t24 = zext<?>(v4189)
   t25 = zext<?>(v4205)
   t26 = (v4206 << 0x1a)
   t27 = (v4124 | v4376)
   t28 = zext<?>(v4390)
   t29 = (v4398 >> 0x34)
   t30 = zext<?>(v4407)
   t31 = zext<?>(v4417)
   t32 = (v4425 >> 0x34)
   t33 = concat(extract<63:16>(v4408), ((extract<15:0>(v4407) + extract<15:0>(v4427)) + zext<?>(v4436)))
   t34 = concat(0x0, (((~(v4459) & ~(v4463)) == 1) ? 0x1 : 0x0))
   t35 = concat(0x0, ((v4509 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v4513)
   t37 = zext<?>(v4521)
   t38 = zext<?>(v4529)
   t39 = (v4383 & v4538)
   t40 = (v4540 - v4559)
   t41 = (v4567 + v4575)
   t42 = (v4530 << 0x34)
   t43 = (v4577 + v4585)
   t44 = (v5710 ^ v5706)
   t45 = (v5712 * v5706)
   t46 = (v5723 >> 0x3c)
   t47 = (v5732 >> 0x20)
   t48 = (v5734 >> (zext<64>(extract<7:0>(v5725)) & 0x3f))
   t49 = (v5741 ^ v5719)
   t50 = (v5759 * v5706)
   t51 = (v5772 ^ v5770)
   t52 = (v5774 * v5770)
   t53 = (v5785 >> 0x3c)
   t54 = (v5794 >> 0x20)
   t55 = (v5796 >> (zext<64>(extract<7:0>(v5787)) & 0x3f))
   t56 = (v5803 ^ v5781)
   t57 = (v5810 * v5770)
   t58 = (v5766 ^ v5817)
   t59 = (v5830 ^ v5828)
   t60 = (v5832 * v5828)
   t61 = (v5843 >> 0x3c)
   t62 = (v5852 >> 0x20)
   t63 = (v5854 >> (zext<64>(extract<7:0>(v5845)) & 0x3f))
   t64 = (v5868 ^ v5821)
   t65 = (v5861 ^ v5839)
   t66 = (v5877 * v5828)
   t67 = (v5884 ^ v5817)
   t68 = (v5895 ^ v5888)
   t69 = (v5897 | v5870)
   t70 = (v5913 ^ v5911)
   t71 = (v5915 * v5911)
   t72 = (v5926 >> 0x3c)
   t73 = (v5935 >> 0x20)
   t74 = (v5937 >> (zext<64>(extract<7:0>(v5928)) & 0x3f))
   t75 = (v5944 ^ v5922)
   t76 = (v5951 * v5911)
   t77 = (v5958 ^ v5817)
   t78 = (v5969 ^ v5962)
   t79 = (v5971 | v5904)
   t80 = concat(0x0, ((v6029 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v6035)
   t82 = (v6058 ^ v6056)
   t83 = (v6060 * v6056)
   t84 = (v6071 >> 0x3c)
   t85 = (v6080 >> 0x20)
   t86 = (v6082 >> (zext<64>(extract<7:0>(v6073)) & 0x3f))
   t87 = (v6089 ^ v6067)
   t88 = (v6096 * v6056)
   t89 = (v6103 ^ v5817)
   t90 = (v6154 - v6146)
   t91 = (v6164 + v6156)
   t92 = (v6178 ^ v6174)
   t93 = (v6180 * v6174)
   t94 = (v6191 >> 0x3c)
   t95 = (v6200 >> 0x20)
   t96 = (v6202 >> (zext<64>(extract<7:0>(v6193)) & 0x3f))
   t97 = (v6218 ^ v6216)
   t98 = (v6220 * v6216)
   t99 = (v6231 >> 0x3c)
  t100 = (v6240 >> 0x20)
  t101 = (v6242 >> (zext<64>(extract<7:0>(v6233)) & 0x3f))
  t102 = (v6209 ^ v6187)
  t103 = (v6256 * v6174)
  t104 = (v6249 ^ v6227)
  t105 = (v6267 * v6216)
  t106 = (v6274 ^ v6263)
  t107 = (v6285 ^ v6278)
  t108 = (v6296 ^ v6294)
  t109 = (v6298 * v6294)
  t110 = (v6309 >> 0x3c)
  t111 = (v6318 >> 0x20)
  t112 = (v6320 >> (zext<64>(extract<7:0>(v6311)) & 0x3f))
  t113 = (v6327 ^ v6305)
  t114 = (v6334 * v6294)
  t115 = (v6341 ^ v6263)
  t116 = (v6352 ^ v6345)
  t117 = (v6166 * v6043)
  t118 = (v6146 + v6361)
  t119 = (v6395 - v6387)
  t120 = (v6354 | v6287)
  t121 = concat(extract<63:8>(v6287), ((v6427 == 1) ? 0x1 : 0x0))
  t122 = concat(extract<63:8>(v6287), 0x0)
  t123 = (v6440 ^ v6438)
  t124 = (v6442 * v6438)
  t125 = (v6453 >> 0x3c)
  t126 = (v6462 >> 0x20)
  t127 = (v6464 >> (zext<64>(extract<7:0>(v6455)) & 0x3f))
  t128 = (v6471 ^ v6449)
  t129 = (v6478 * v6438)
  t130 = (v6485 ^ v6263)
  t131 = concat(0x0, ((v6504 == 1) ? 0x1 : 0x0))
  t132 = (v6534 ^ v6532)
  t133 = (v6536 * v6532)
  t134 = (v6547 >> 0x3c)
  t135 = (v6556 >> 0x20)
  t136 = (v6558 >> (zext<64>(extract<7:0>(v6549)) & 0x3f))
  t137 = (v6565 ^ v6543)
  t138 = (v6572 * v6532)
  t139 = (v6579 ^ v6263)
  t140 = (v6601 - v6387)
  t141 = (v6619 + v6611)
  t142 = (v6654 - v6646)
  t143 = (v6666 ^ v6664)
  t144 = (v6668 * v6664)
  t145 = (v6679 >> 0x3c)
  t146 = (v6688 >> 0x20)
  t147 = (v6690 >> (zext<64>(extract<7:0>(v6681)) & 0x3f))
  t148 = (v6706 ^ v6704)
  t149 = (v6708 * v6704)
  t150 = (v6719 >> 0x3c)
  t151 = (v6728 >> 0x20)
  t152 = (v6730 >> (zext<64>(extract<7:0>(v6721)) & 0x3f))
  t153 = (v6697 ^ v6675)
  t154 = (v6744 * v6664)
  t155 = (v6737 ^ v6715)
  t156 = (v6755 * v6704)
  t157 = (v6762 ^ v6751)
  t158 = (v6773 ^ v6766)
  t159 = (v6784 ^ v6782)
  t160 = (v6786 * v6782)
  t161 = (v6797 >> 0x3c)
  t162 = (v6806 >> 0x20)
  t163 = (v6808 >> (zext<64>(extract<7:0>(v6799)) & 0x3f))
  t164 = (v6815 ^ v6793)
  t165 = (v6822 * v6782)
  t166 = (v6829 ^ v6751)
  t167 = (v6840 ^ v6833)
  t168 = (v6851 ^ v6849)
  t169 = (v6853 * v6849)
  t170 = (v6864 >> 0x3c)
  t171 = (v6873 >> 0x20)
  t172 = (v6875 >> (zext<64>(extract<7:0>(v6866)) & 0x3f))
  t173 = (v6842 | v6775)
  t174 = (v6882 ^ v6860)
  t175 = (v6896 * v6849)
  t176 = (v6903 ^ v6751)
  t177 = (v6914 ^ v6907)
  t178 = (v6916 | v6889)
  t179 = concat(0x0, ((v6967 == 1) ? 0x1 : 0x0))
  t180 = (v6984 ^ v6982)
  t181 = (v6986 * v6982)
  t182 = (v6997 >> 0x3c)
  t183 = (v7006 >> 0x20)
  t184 = (v7008 >> (zext<64>(extract<7:0>(v6999)) & 0x3f))
  t185 = (v7015 ^ v6993)
  t186 = (v7022 * v6982)
  t187 = (v7029 ^ v6751)
  t188 = (v7033 - v6387)
  t189 = (v7072 + v7064)
  t190 = (v7082 + v6361)
  t191 = (v7106 + v7118)
  t192 = (v7147 - v5708)
  t193 = (v7177 * v7149)
  t194 = (v7184 + v5708)
  t195 = -(v7214)
  t196 = (v7149 - v7230)
  t197 = (v7407 - v7401)
  t198 = (v7362 - v7401)
  t199 = (v7509 | v5984)
  t200 = (v7518 * v7511)
  t201 = (v7528 - v7520)
  t202 = (v7501 - v7520)
  t203 = (v7642 * v7524)
  t204 = -(v7655)
  t205 = (v7634 - v7655)
  t206 = (v7746 * v7524)
  t207 = (v7763 - v7748)
  t208 = (v7738 - v7748)
  t209 = (v8332 - v8334)
  t210 = (v8346 + v8334)
  t211 = (v8358 + v6107)
  t212 = -(v8350)
  t213 = (v8405 | v8412)
  t214 = (v8360 + v8423)
  t215 = (v8431 * v8412)
  t216 = (v8453 * v8412)
  t217 = (v8412 * v8395)
  t218 = (v8482 - v8350)
  t219 = (v8484 - v8476)
  t220 = (v8395 - v8476)
  t221 = (v8476 + v8350)
  t222 = (v8565 * v8582)
  t223 = (v8480 - v8612)
  t224 = (v8626 * v8612)
  t225 = (v8691 * v8693)
  t226 = (v8709 * v8701)
  t227 = (v8722 - v8716)
  t228 = (v8781 * v8773)
  t229 = (v8789 - v8783)
  t230 = (v8773 - v8783)
  t231 = (v8868 * v8582)
  t232 = -(v8899)
  t233 = (v8915 * v8899)
  t234 = (v8941 - v8899)
  t235 = (v8423 + v6583)
  t236 = (v9020 - v8439)
  t237 = (v9046 + v9038)
  t238 = (v9140 - v9142)
  t239 = (v9152 + v9144)
  t240 = (v9174 + v9166)
  t241 = (v9196 + v9188)
  t242 = (v9220 + v9218)
  t243 = (v9234 + v9142)
  t244 = (v9282 + v9274)
  t245 = (v9284 + v7128)
  t246 = extract<63:56>(v2048)
  t247 = extract<55:48>(v2048)
  t248 = extract<47:40>(v2048)
  t249 = extract<39:32>(v2048)
  t250 = extract<31:24>(v2048)
  t251 = extract<23:16>(v2048)
  t252 = extract<15:8>(v2048)
  t253 = extract<63:56>(v2050)
  t254 = extract<55:48>(v2050)
  t255 = extract<47:40>(v2050)
  t256 = extract<39:32>(v2050)
  t257 = extract<31:24>(v2050)
  t258 = extract<23:16>(v2050)
  t259 = extract<15:8>(v2050)
  t260 = extract<63:56>(v2054)
  t261 = extract<55:48>(v2054)
  t262 = extract<47:40>(v2054)
  t263 = extract<39:32>(v2054)
  t264 = extract<31:24>(v2054)
  t265 = extract<23:16>(v2054)
  t266 = extract<15:8>(v2054)
  t267 = extract<63:56>(v2058)
  t268 = extract<55:48>(v2058)
  t269 = extract<47:40>(v2058)
  t270 = extract<39:32>(v2058)
  t271 = extract<31:24>(v2058)
  t272 = extract<23:16>(v2058)
  t273 = extract<15:8>(v2058)
  t274 = extract<63:56>(v2056)
  t275 = extract<55:48>(v2056)
  t276 = extract<47:40>(v2056)
  t277 = extract<39:32>(v2056)
  t278 = extract<31:24>(v2056)
  t279 = extract<23:16>(v2056)
  t280 = extract<15:8>(v2056)
  t281 = extract<63:56>(v2051)
  t282 = extract<55:48>(v2051)
  t283 = extract<47:40>(v2051)
  t284 = extract<39:32>(v2051)
  t285 = extract<31:24>(v2051)
  t286 = extract<23:16>(v2051)
  t287 = extract<15:8>(v2051)
  t288 = extract<63:56>(v2053)
  t289 = extract<55:48>(v2053)
  t290 = extract<47:40>(v2053)
  t291 = extract<39:32>(v2053)
  t292 = extract<31:24>(v2053)
  t293 = extract<23:16>(v2053)
  t294 = extract<15:8>(v2053)
  t295 = extract<63:56>(v2055)
  t296 = extract<55:48>(v2055)
  t297 = extract<47:40>(v2055)
  t298 = extract<39:32>(v2055)
  t299 = extract<31:24>(v2055)
  t300 = extract<23:16>(v2055)
  t301 = extract<15:8>(v2055)
  t302 = extract<63:56>(v2057)
  t303 = extract<55:48>(v2057)
  t304 = extract<47:40>(v2057)
  t305 = extract<39:32>(v2057)
  t306 = extract<31:24>(v2057)
  t307 = extract<23:16>(v2057)
  t308 = extract<15:8>(v2057)
  t309 = extract<63:56>(v2403)
  t310 = extract<55:48>(v2403)
  t311 = extract<47:40>(v2403)
  t312 = extract<39:32>(v2403)
  t313 = extract<31:24>(v2403)
  t314 = extract<23:16>(v2403)
  t315 = extract<15:8>(v2403)
  t316 = extract<63:56>(v2059)
  t317 = extract<55:48>(v2059)
  t318 = extract<47:40>(v2059)
  t319 = extract<39:32>(v2059)
  t320 = extract<31:24>(v2059)
  t321 = extract<23:16>(v2059)
  t322 = extract<15:8>(v2059)
  t323 = extract<63:56>(v2049)
  t324 = extract<55:48>(v2049)
  t325 = extract<47:40>(v2049)
  t326 = extract<39:32>(v2049)
  t327 = extract<31:24>(v2049)
  t328 = extract<23:16>(v2049)
  t329 = extract<15:8>(v2049)
  t330 = extract<63:56>(v3548)
  t331 = extract<55:48>(v3548)
  t332 = extract<47:40>(v3548)
  t333 = extract<39:32>(v3548)
  t334 = extract<31:24>(v3548)
  t335 = extract<23:16>(v3548)
  t336 = extract<15:8>(v3548)
  t337 = extract<63:56>(v3570)
  t338 = extract<55:48>(v3570)
  t339 = extract<47:40>(v3570)
  t340 = extract<39:32>(v3570)
  t341 = extract<31:24>(v3570)
  t342 = extract<23:16>(v3570)
  t343 = extract<15:8>(v3570)
  t344 = extract<63:56>(v3949)
  t345 = extract<55:48>(v3949)
  t346 = extract<47:40>(v3949)
  t347 = extract<39:32>(v3949)
  t348 = extract<31:24>(v3949)
  t349 = extract<23:16>(v3949)
  t350 = extract<15:8>(v3949)
  t351 = extract<63:56>(v3970)
  t352 = extract<55:48>(v3970)
  t353 = extract<47:40>(v3970)
  t354 = extract<39:32>(v3970)
  t355 = extract<31:24>(v3970)
  t356 = extract<23:16>(v3970)
  t357 = extract<15:8>(v3970)
  t358 = extract<63:56>(v3985)
  t359 = extract<55:48>(v3985)
  t360 = extract<47:40>(v3985)
  t361 = extract<39:32>(v3985)
  t362 = extract<31:24>(v3985)
  t363 = extract<23:16>(v3985)
  t364 = extract<15:8>(v3985)
  t365 = extract<31:0>(v3985)
  t366 = extract<63:56>(v4041)
  t367 = extract<55:48>(v4041)
  t368 = extract<47:40>(v4041)
  t369 = extract<39:32>(v4041)
  t370 = extract<31:24>(v4041)
  t371 = extract<23:16>(v4041)
  t372 = extract<15:8>(v4041)
  t373 = extract<95:64>((0x9638d3d81ea4bfe4 * zext<?>(v3985)))
  t374 = extract<31:0>(v4041)
  t375 = (v4070 & 0x3ffffff)
  t376 = extract<63:56>(v3966)
  t377 = extract<55:48>(v3966)
  t378 = extract<47:40>(v3966)
  t379 = extract<39:32>(v3966)
  t380 = extract<31:24>(v3966)
  t381 = extract<23:16>(v3966)
  t382 = extract<15:8>(v3966)
  t383 = extract<31:0>((v3966 + v4041))
  t384 = (v4094 & 0x3ffffff)
  t385 = (extract<31:0>(v3966) + extract<31:0>(v4041))
  t386 = (v4105 + 0x10)
  t387 = (v4114 & 0x3ffffff)
  t388 = extract<31:0>(v4138)
  t389 = (v4145 & 0x3ffffff)
  t390 = (v4073 - v4097)
  t391 = (extract<31:0>(v4131) + extract<31:0>(v4175))
  t392 = extract<31:0>((v4178 + v4138))
  t393 = (v4186 & 0x3ffffff)
  t394 = (v4123 - v4097)
  t395 = ((extract<31:0>(v4138) + v4177) + zext<?>(v4199))
  t396 = extract<63:56>(v4227)
  t397 = extract<55:48>(v4227)
  t398 = extract<47:40>(v4227)
  t399 = extract<39:32>(v4227)
  t400 = extract<31:24>(v4227)
  t401 = extract<23:16>(v4227)
  t402 = extract<15:8>(v4227)
  t403 = extract<63:56>(v4240)
  t404 = extract<55:48>(v4240)
  t405 = extract<47:40>(v4240)
  t406 = extract<39:32>(v4240)
  t407 = extract<31:24>(v4240)
  t408 = extract<23:16>(v4240)
  t409 = extract<15:8>(v4240)
  t410 = extract<63:56>(v4266)
  t411 = extract<55:48>(v4266)
  t412 = extract<47:40>(v4266)
  t413 = extract<39:32>(v4266)
  t414 = extract<31:24>(v4266)
  t415 = extract<23:16>(v4266)
  t416 = extract<15:8>(v4266)
  t417 = extract<63:56>(v4292)
  t418 = extract<55:48>(v4292)
  t419 = extract<47:40>(v4292)
  t420 = extract<39:32>(v4292)
  t421 = extract<31:24>(v4292)
  t422 = extract<23:16>(v4292)
  t423 = extract<15:8>(v4292)
  t424 = extract<63:56>(v4305)
  t425 = extract<55:48>(v4305)
  t426 = extract<47:40>(v4305)
  t427 = extract<39:32>(v4305)
  t428 = extract<31:24>(v4305)
  t429 = extract<23:16>(v4305)
  t430 = extract<15:8>(v4305)
  t431 = extract<63:56>(v4318)
  t432 = extract<55:48>(v4318)
  t433 = extract<47:40>(v4318)
  t434 = extract<39:32>(v4318)
  t435 = extract<31:24>(v4318)
  t436 = extract<23:16>(v4318)
  t437 = extract<15:8>(v4318)
  t438 = extract<63:56>(v4331)
  t439 = extract<55:48>(v4331)
  t440 = extract<47:40>(v4331)
  t441 = extract<39:32>(v4331)
  t442 = extract<31:24>(v4331)
  t443 = extract<23:16>(v4331)
  t444 = extract<15:8>(v4331)
  t445 = extract<63:56>(v4344)
  t446 = extract<55:48>(v4344)
  t447 = extract<47:40>(v4344)
  t448 = extract<39:32>(v4344)
  t449 = extract<31:24>(v4344)
  t450 = extract<23:16>(v4344)
  t451 = extract<15:8>(v4344)
  t452 = (v4059 << 0xc)
  t453 = (extract<31:0>(v4400) | v4390)
  t454 = (v4205 & 0x3ffffff)
  t455 = (v4417 - v4189)
  t456 = (v4148 - v4189)
  t457 = (v4177 & 0x3ffffff)
  t458 = (extract<31:0>(v4511) & extract<31:0>(v4175))
  t459 = (v4513 | extract<31:0>(v4495))
  t460 = (v4521 + extract<31:0>(v4442))
  t461 = (extract<31:0>(v6033) & 0x1)
  t462 = extract<63:56>(v6036)
  t463 = extract<55:48>(v6036)
  t464 = extract<47:40>(v6036)
  t465 = extract<39:32>(v6036)
  t466 = extract<31:24>(v6035)
  t467 = extract<23:16>(v6035)
  t468 = extract<15:8>(v6035)
  t469 = extract<63:56>(v6107)
  t470 = extract<55:48>(v6107)
  t471 = extract<47:40>(v6107)
  t472 = extract<39:32>(v6107)
  t473 = extract<31:24>(v6107)
  t474 = extract<23:16>(v6107)
  t475 = extract<15:8>(v6107)
  t476 = extract<63:56>(v6361)
  t477 = extract<55:48>(v6361)
  t478 = extract<47:40>(v6361)
  t479 = extract<39:32>(v6361)
  t480 = extract<31:24>(v6361)
  t481 = extract<23:16>(v6361)
  t482 = extract<15:8>(v6361)
  t483 = (v6489 - v6496)
  t484 = extract<63:56>(v6583)
  t485 = extract<55:48>(v6583)
  t486 = extract<47:40>(v6583)
  t487 = extract<39:32>(v6583)
  t488 = extract<31:24>(v6583)
  t489 = extract<23:16>(v6583)
  t490 = extract<15:8>(v6583)
  t491 = extract<63:56>(v7128)
  t492 = extract<55:48>(v7128)
  t493 = extract<47:40>(v7128)
  t494 = extract<39:32>(v7128)
  t495 = extract<31:24>(v7128)
  t496 = extract<23:16>(v7128)
  t497 = extract<15:8>(v7128)
  t498 = extract<63:56>(v7334)
  t499 = extract<55:48>(v7334)
  t500 = extract<47:40>(v7334)
  t501 = extract<39:32>(v7334)
  t502 = extract<31:24>(v7334)
  t503 = extract<23:16>(v7334)
  t504 = extract<15:8>(v7334)
  t505 = extract<63:56>(v7476)
  t506 = extract<55:48>(v7476)
  t507 = extract<47:40>(v7476)
  t508 = extract<39:32>(v7476)
  t509 = extract<31:24>(v7476)
  t510 = extract<23:16>(v7476)
  t511 = extract<15:8>(v7476)
  t512 = extract<63:56>(v7524)
  t513 = extract<55:48>(v7524)
  t514 = extract<47:40>(v7524)
  t515 = extract<39:32>(v7524)
  t516 = extract<31:24>(v7524)
  t517 = extract<23:16>(v7524)
  t518 = extract<15:8>(v7524)
  t519 = extract<63:56>(v7715)
  t520 = extract<55:48>(v7715)
  t521 = extract<47:40>(v7715)
  t522 = extract<39:32>(v7715)
  t523 = extract<31:24>(v7715)
  t524 = extract<23:16>(v7715)
  t525 = extract<15:8>(v7715)
  t526 = extract<63:56>(v8098)
  t527 = extract<55:48>(v8098)
  t528 = extract<47:40>(v8098)
  t529 = extract<39:32>(v8098)
  t530 = extract<31:24>(v8098)
  t531 = extract<23:16>(v8098)
  t532 = extract<15:8>(v8098)
  t533 = extract<63:56>(v8111)
  t534 = extract<55:48>(v8111)
  t535 = extract<47:40>(v8111)
  t536 = extract<39:32>(v8111)
  t537 = extract<31:24>(v8111)
  t538 = extract<23:16>(v8111)
  t539 = extract<15:8>(v8111)
  t540 = extract<63:56>(v8124)
  t541 = extract<55:48>(v8124)
  t542 = extract<47:40>(v8124)
  t543 = extract<39:32>(v8124)
  t544 = extract<31:24>(v8124)
  t545 = extract<23:16>(v8124)
  t546 = extract<15:8>(v8124)
  t547 = extract<63:56>(v7624)
  t548 = extract<55:48>(v7624)
  t549 = extract<47:40>(v7624)
  t550 = extract<39:32>(v7624)
  t551 = extract<31:24>(v7624)
  t552 = extract<23:16>(v7624)
  t553 = extract<15:8>(v7624)
  t554 = extract<63:56>(v8148)
  t555 = extract<55:48>(v8148)
  t556 = extract<47:40>(v8148)
  t557 = extract<39:32>(v8148)
  t558 = extract<31:24>(v8148)
  t559 = extract<23:16>(v8148)
  t560 = extract<15:8>(v8148)
  t561 = extract<63:56>(v7813)
  t562 = extract<55:48>(v7813)
  t563 = extract<47:40>(v7813)
  t564 = extract<39:32>(v7813)
  t565 = extract<31:24>(v7813)
  t566 = extract<23:16>(v7813)
  t567 = extract<15:8>(v7813)
  t568 = extract<63:56>(v8313)
  t569 = extract<55:48>(v8313)
  t570 = extract<47:40>(v8313)
  t571 = extract<39:32>(v8313)
  t572 = extract<31:24>(v8313)
  t573 = extract<23:16>(v8313)
  t574 = extract<15:8>(v8313)
  t575 = extract<63:56>(v8461)
  t576 = extract<55:48>(v8461)
  t577 = extract<47:40>(v8461)
  t578 = extract<39:32>(v8461)
  t579 = extract<31:24>(v8461)
  t580 = extract<23:16>(v8461)
  t581 = extract<15:8>(v8461)
  t582 = extract<63:56>(v8542)
  t583 = extract<55:48>(v8542)
  t584 = extract<47:40>(v8542)
  t585 = extract<39:32>(v8542)
  t586 = extract<31:24>(v8542)
  t587 = extract<23:16>(v8542)
  t588 = extract<15:8>(v8542)
  t589 = extract<63:56>(v8593)
  t590 = extract<55:48>(v8593)
  t591 = extract<47:40>(v8593)
  t592 = extract<39:32>(v8593)
  t593 = extract<31:24>(v8593)
  t594 = extract<23:16>(v8593)
  t595 = extract<15:8>(v8593)
  t596 = extract<63:56>(v8672)
  t597 = extract<55:48>(v8672)
  t598 = extract<47:40>(v8672)
  t599 = extract<39:32>(v8672)
  t600 = extract<31:24>(v8672)
  t601 = extract<23:16>(v8672)
  t602 = extract<15:8>(v8672)
  t603 = extract<63:56>(v8750)
  t604 = extract<55:48>(v8750)
  t605 = extract<47:40>(v8750)
  t606 = extract<39:32>(v8750)
  t607 = extract<31:24>(v8750)
  t608 = extract<23:16>(v8750)
  t609 = extract<15:8>(v8750)
  t610 = extract<63:56>(v8845)
  t611 = extract<55:48>(v8845)
  t612 = extract<47:40>(v8845)
  t613 = extract<39:32>(v8845)
  t614 = extract<31:24>(v8845)
  t615 = extract<23:16>(v8845)
  t616 = extract<15:8>(v8845)
  t617 = extract<63:56>(v8880)
  t618 = extract<55:48>(v8880)
  t619 = extract<47:40>(v8880)
  t620 = extract<39:32>(v8880)
  t621 = extract<31:24>(v8880)
  t622 = extract<23:16>(v8880)
  t623 = extract<15:8>(v8880)
  t624 = extract<63:56>(v9001)
  t625 = extract<55:48>(v9001)
  t626 = extract<47:40>(v9001)
  t627 = extract<39:32>(v9001)
  t628 = extract<31:24>(v9001)
  t629 = extract<23:16>(v9001)
  t630 = extract<15:8>(v9001)
  t631 = extract<63:56>(v9060)
  t632 = extract<55:48>(v9060)
  t633 = extract<47:40>(v9060)
  t634 = extract<39:32>(v9060)
  t635 = extract<31:24>(v9060)
  t636 = extract<23:16>(v9060)
  t637 = extract<15:8>(v9060)
  t638 = extract<7:0>(v9360)
  t639 = (0x2 * extract<7:0>(v9360))
  t640 = (0x3 * extract<7:0>(v9360))
  t641 = (0x4 * extract<7:0>(v9360))
  t642 = (0x5 * extract<7:0>(v9360))
  t643 = (0x6 * extract<7:0>(v9360))
  t644 = (0x7 * extract<7:0>(v9360))
  t645 = (0x8 * extract<7:0>(v9360))
  t646 = (0x9 * extract<7:0>(v9360))
  t647 = (0xa * extract<7:0>(v9360))
  t648 = (0xb * extract<7:0>(v9360))
  t649 = (0xc * extract<7:0>(v9360))
  t650 = (0xd * extract<7:0>(v9360))
  t651 = (0xe * extract<7:0>(v9360))
  t652 = (0xf * extract<7:0>(v9360))
  t653 = (0x10 * extract<7:0>(v9360))
  t654 = (0x11 * extract<7:0>(v9360))
  t655 = (0x12 * extract<7:0>(v9360))
  t656 = (0x13 * extract<7:0>(v9360))
  t657 = (0x14 * extract<7:0>(v9360))
  t658 = (0x15 * extract<7:0>(v9360))
  t659 = (0x16 * extract<7:0>(v9360))
  t660 = (0x17 * extract<7:0>(v9360))
  t661 = (0x18 * extract<7:0>(v9360))
  t662 = (0x19 * extract<7:0>(v9360))
  t663 = (0x1a * extract<7:0>(v9360))
  t664 = (0x1b * extract<7:0>(v9360))
  t665 = (0x1c * extract<7:0>(v9360))
  t666 = (0x1d * extract<7:0>(v9360))
  t667 = (0x1e * extract<7:0>(v9360))
  t668 = (0x1f * extract<7:0>(v9360))
  t669 = (0x20 * extract<7:0>(v9360))
  t670 = (0x21 * extract<7:0>(v9360))
  t671 = (0x22 * extract<7:0>(v9360))
  t672 = (0x23 * extract<7:0>(v9360))
  t673 = (0x24 * extract<7:0>(v9360))
  t674 = (0x25 * extract<7:0>(v9360))
  t675 = (0x26 * extract<7:0>(v9360))
  t676 = (0x27 * extract<7:0>(v9360))
  t677 = (0x28 * extract<7:0>(v9360))
  t678 = (0x29 * extract<7:0>(v9360))
  t679 = (0x2a * extract<7:0>(v9360))
  t680 = (0x2b * extract<7:0>(v9360))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14174abb1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424cfe9b: mov rbp, rsp
    rbp = v2770;

    // 0x1424cfea5: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1424cfee4: mov r8, rcx
    r8 = v2839;

    // 0x1424cfeeb: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1424cfef3: mov r10, r12
    r10 = v2673;

    // 0x1424cff0f: mov rsi, rcx
    rsi = v2886;

    // 0x1424cff28: mov r11, rcx
    r11 = v2918;

    // 0x1424cff45: mov r12, rdx
    r12 = v2792;

    // 0x1424cff58: imul rdx, r11
    rdx = v2952;

    // 0x1424cff6f: mov r9, rdx
    r9 = v2973;

    // 0x1424cff94: sub rcx, rax
    rcx = v3026;

    // 0x1424cffa4: mov rdx, qword ptr [r10 + 0xf0]
    rdx = v2406;

    // 0x1424cffb2: add r9, rax
    r9 = v3058;

    // 0x1424cffb5: mov rcx, rdx
    rcx = v3052;

    // 0x1424cffb8: mov r8, rdx
    r8 = v3052;

    // 0x1424cffd0: mov rax, rcx
    rax = v3089;

    // 0x1424cffd6: mov rsi, rax
    rsi = v3100;

    // 0x1424cffd9: add r9, rdi
    r9 = v3066;

    // 0x1424d000f: add rax, rsi
    rax = v3105;

    // 0x1424d0044: mov rsi, rax
    rsi = v3163;

    // 0x1424d0050: mov r9, rax
    r9 = v3163;

    // 0x1424d0082: mov r15, rax
    r15 = v3163;

    // 0x1424d00fb: imul rdx, r11
    rdx = v3540;

    // 0x1424d00ff: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2673;

    // 0x1424d0106: mov rdi, qword ptr [r9 + 0x100]
    rdi = v2055;

    // 0x1424d0121: imul rsi, rdi
    rsi = t1;

    // 0x1424d0129: add rax, rsi
    rax = t2;

    // 0x1424d012c: sub rax, rdx
    rax = t3;

    // 0x1424d0144: add rcx, rax
    rcx = v3611;

    // 0x1424d0158: mov rsi, qword ptr [rbp - 8]
    rsi = v3007;

    // 0x1424d015c: mov rax, rsi
    rax = v3651;

    // 0x1424d016f: mov rdx, r11
    rdx = v2920;

    // 0x1424d0172: imul rcx, r11
    rcx = v3665;

    // 0x1424d0189: mov rax, rsi
    rax = v3651;

    // 0x1424d018c: mov rdi, rsi
    rdi = v3651;

    // 0x1424d019f: imul rcx, rdx
    rcx = v3718;

    // 0x1424d01b6: mov rax, rdi
    rax = v3706;

    // 0x1424d01c9: imul rcx, rdx
    rcx = v3767;

    // 0x1424d01e8: mov rax, rdi
    rax = v3706;

    // 0x1424d01ff: imul rcx, rdx
    rcx = v3838;

    // 0x1424d021a: mov r10, r12
    r10 = v2940;

    // 0x1424d0221: mov r13, rdi
    r13 = v3706;

    // 0x1424d0234: mov rax, r13
    rax = v3922;

    // 0x1424d0237: imul rax, rdx
    rax = v3930;

    // 0x1424d023f: mov r12, r9
    r12 = v3546;

    // 0x1424d0242: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x1424d025e: imul r9, rcx
    r9 = t4;

    // 0x1424d0262: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1424d027b: imul rsi, rax
    rsi = t5;

    // 0x1424d02a5: mov ecx, esi
    rcx = t6;

    // 0x1424d02aa: mul rsi
    rax = t7;
    rdx = t8;

    // 0x1424d02b4: mov rdi, rdx
    rdi = v4042;

    // 0x1424d02b7: add edi, ecx
    rdi = t9;

    // 0x1424d02bf: mov edx, eax
    rdx = t10;

    // 0x1424d02c1: and edx, r10d
    rdx = t11;

    // 0x1424d02c4: mov rsi, r9
    rsi = v3966;

    // 0x1424d02cb: lea ecx, [r9 + rax]
    rcx = t12;

    // 0x1424d02cf: and ecx, r10d
    rcx = t13;

    // 0x1424d02d2: add r9d, eax
    r9 = t14;

    // 0x1424d02d5: add r9d, 0x10
    r9 = t15;

    // 0x1424d02d9: and r9d, r10d
    r9 = t16;

    // 0x1424d02dc: shr rsi, 0x1a
    rsi = t17;

    // 0x1424d02e0: shr rax, 0x1a
    rax = t18;

    // 0x1424d02e4: mov ebx, eax
    rbx = t19;

    // 0x1424d02e6: and ebx, r10d
    rbx = t20;

    // 0x1424d02ef: mov r10, r12
    r10 = v3947;

    // 0x1424d02f7: seta r12b
    r12 = t21;

    // 0x1424d02fb: add esi, r12d
    rsi = t22;

    // 0x1424d02fe: lea edx, [rsi + rax]
    rdx = t23;

    // 0x1424d0301: and edx, r15d
    rdx = t24;

    // 0x1424d0307: adc eax, esi
    rax = t25;

    // 0x1424d0309: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x1424d0313: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x1424d031e: mov rcx, qword ptr [r10 + 0x30]
    rcx = v2050;

    // 0x1424d0331: mov rcx, qword ptr [r10 + 0x50]
    rcx = v2054;

    // 0x1424d033c: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2390;

    // 0x1424d034a: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v2051;

    // 0x1424d0358: mov rcx, qword ptr [r10 + 0xf8]
    rcx = v2053;

    // 0x1424d0366: mov rcx, qword ptr [r10 + 0x120]
    rcx = v2057;

    // 0x1424d0374: mov rcx, qword ptr [r10 + 0x150]
    rcx = v2403;

    // 0x1424d0382: mov rcx, qword ptr [r10 + 0x158]
    rcx = v2059;

    // 0x1424d039a: mov r10, qword ptr [rbp - 0x60]
    r10 = v3107;

    // 0x1424d039e: mov r15, qword ptr [rbp - 0x10]
    r15 = v3623;

    // 0x1424d03a6: mov ecx, eax
    rcx = t25;

    // 0x1424d03a8: shl rax, 0x1a
    rax = t26;

    // 0x1424d03ac: or r9, rax
    r9 = t27;

    // 0x1424d03af: shl edi, 0xc
    rdi = t28;

    // 0x1424d03b2: mov rax, qword ptr [rbp - 0xd0]
    rax = v4041;

    // 0x1424d03b9: shr rax, 0x34
    rax = t29;

    // 0x1424d03bd: or eax, edi
    rax = t30;

    // 0x1424d03c4: and ecx, edi
    rcx = t31;

    // 0x1424d03c6: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3966;

    // 0x1424d03ca: shr rdi, 0x34
    rdi = t32;

    // 0x1424d03d0: adc ax, di
    rax = t33;

    // 0x1424d03fe: seta cl
    rcx = t34;

    // 0x1424d0409: sete dl
    rdx = t35;

    // 0x1424d040c: and edx, r12d
    rdx = t36;

    // 0x1424d040f: or edx, ecx
    rdx = t37;

    // 0x1424d0411: add edx, eax
    rdx = t38;

    // 0x1424d041d: and r9, rax
    r9 = t39;

    // 0x1424d0420: mov r11, qword ptr [rbp - 0x50]
    r11 = v2854;

    // 0x1424d0427: mov rax, qword ptr [rbp - 0x48]
    rax = v3932;

    // 0x1424d042e: sub r9, r8
    r9 = t40;

    // 0x1424d043b: add r9, rcx
    r9 = t41;

    // 0x1424d043e: shl rdx, 0x34
    rdx = t42;

    // 0x1424d0442: add r9, rdx
    r9 = t43;

    // 0x1424d0448: mov r12, qword ptr [rbp - 0x18]
    r12 = v2886;

    // 0x1424d0450: sub r13, r9
    r13 = v4600;

    // 0x1424d0453: add r9, r8
    r9 = v4559;

    // 0x1424d0456: mov r10, qword ptr [rbp - 0x20]
    r10 = v2839;

    // 0x1424d045e: add r9, r13
    r9 = v4622;

    // 0x1424d046b: mov r14, qword ptr [rbp - 0x68]
    r14 = v2940;

    // 0x1424d0472: mov rdx, qword ptr [rbp - 8]
    rdx = v3007;

    // 0x1424d0476: mov rax, rdx
    rax = v4655;

    // 0x1424d0489: mov rsi, rcx
    rsi = v4669;

    // 0x1424d048c: mov r15, qword ptr [rbp - 0x28]
    r15 = v3673;

    // 0x1424d0490: imul rsi, r15
    rsi = v4677;

    // 0x1424d04a1: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4279;

    // 0x1424d04a8: mov rax, rbx
    rax = v4694;

    // 0x1424d04c7: mov rdi, r13
    rdi = v4648;

    // 0x1424d04d0: mov r13, r12
    r13 = v4608;

    // 0x1424d04d7: sub rcx, r8
    rcx = v4740;

    // 0x1424d04da: add rdi, r8
    rdi = v4758;

    // 0x1424d04e1: add rdi, rcx
    rdi = v4780;

    // 0x1424d04f5: mov rsi, rdx
    rsi = v4655;

    // 0x1424d0518: mov rax, rcx
    rax = v4832;

    // 0x1424d051b: imul rax, r15
    rax = v4857;

    // 0x1424d051f: mov r12, r15
    r12 = v4679;

    // 0x1424d0542: sub rcx, r8
    rcx = v4891;

    // 0x1424d0545: add rdi, r8
    rdi = v4907;

    // 0x1424d054c: mov r15, r10
    r15 = v4630;

    // 0x1424d054f: add rdi, rcx
    rdi = v4927;

    // 0x1424d056f: imul rax, r12
    rax = v4968;

    // 0x1424d05a7: sub rcx, rsi
    rcx = v5028;

    // 0x1424d05ba: add rax, rsi
    rax = v5054;

    // 0x1424d05c1: add rax, r8
    rax = v5062;

    // 0x1424d05ff: add rdx, rsi
    rdx = v5082;

    // 0x1424d0606: sub rcx, rsi
    rcx = v5128;

    // 0x1424d0654: add r8, r10
    r8 = v5223;

    // 0x1424d0661: mov r12, qword ptr [rbp - 0x60]
    r12 = v4482;

    // 0x1424d0665: mov r11, r12
    r11 = v5245;

    // 0x1424d0668: xor r11, r10
    r11 = v5243;

    // 0x1424d066f: mov rcx, r11
    rcx = v5256;

    // 0x1424d0676: mov rbx, r11
    rbx = v5256;

    // 0x1424d068d: mov r15, r12
    r15 = v5245;

    // 0x1424d0690: xor r15, r14
    r15 = v5292;

    // 0x1424d0697: mov rcx, r15
    rcx = v5303;

    // 0x1424d069e: mov r11, r15
    r11 = v5303;

    // 0x1424d06c0: mov r15, r12
    r15 = v5245;

    // 0x1424d06c3: mov r13, r12
    r13 = v5245;

    // 0x1424d06c6: xor r15, r14
    r15 = v5354;

    // 0x1424d06cd: mov rcx, r15
    rcx = v5367;

    // 0x1424d06d4: mov r12, r15
    r12 = v5367;

    // 0x1424d070c: mov r15, r13
    r15 = v5358;

    // 0x1424d070f: xor r15, rbx
    r15 = v5433;

    // 0x1424d0716: mov rcx, r15
    rcx = v5444;

    // 0x1424d071d: mov r12, r15
    r12 = v5444;

    // 0x1424d0752: mov r14, qword ptr [rbp - 0x38]
    r14 = v3798;

    // 0x1424d076b: mov r14, qword ptr [rbp - 0x30]
    r14 = v3869;

    // 0x1424d0799: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4792;

    // 0x1424d07d6: mov rdx, r13
    rdx = v5358;

    // 0x1424d07d9: xor rdx, rax
    rdx = v5616;

    // 0x1424d07e0: mov rcx, rdx
    rcx = v5627;

    // 0x1424d07e7: mov r9, rdx
    r9 = v5627;

    // 0x1424d07f1: mov rcx, qword ptr [rbp - 8]
    rcx = v5140;

    // 0x1424d0820: mov r13, qword ptr [rbp - 0x90]
    r13 = v4266;

    // 0x1424d0827: mov rsi, r13
    rsi = v5708;

    // 0x1424d082a: xor rsi, rax
    rsi = t44;

    // 0x1424d082d: imul rsi, rax
    rsi = t45;

    // 0x1424d0831: mov rcx, rsi
    rcx = v5719;

    // 0x1424d0834: shr rcx, 0x3c
    rcx = t46;

    // 0x1424d0838: mov rdx, rsi
    rdx = v5719;

    // 0x1424d083b: shr rdx, 0x20
    rdx = t47;

    // 0x1424d083f: shr rdx, cl
    rdx = t48;

    // 0x1424d0848: xor rdx, rsi
    rdx = t49;

    // 0x1424d084b: imul rdx, rax
    rdx = t50;

    // 0x1424d0859: mov r8, r13
    r8 = v5708;

    // 0x1424d085c: xor r8, rsi
    r8 = t51;

    // 0x1424d085f: imul r8, rsi
    r8 = t52;

    // 0x1424d0863: mov rcx, r8
    rcx = v5781;

    // 0x1424d0866: shr rcx, 0x3c
    rcx = t53;

    // 0x1424d086a: mov rax, r8
    rax = v5781;

    // 0x1424d086d: shr rax, 0x20
    rax = t54;

    // 0x1424d0871: shr rax, cl
    rax = t55;

    // 0x1424d0874: xor rax, r8
    rax = t56;

    // 0x1424d0877: imul rax, rsi
    rax = t57;

    // 0x1424d087b: xor rdx, rax
    rdx = t58;

    // 0x1424d0888: mov r8, r13
    r8 = v5708;

    // 0x1424d088b: xor r8, rsi
    r8 = t59;

    // 0x1424d088e: imul r8, rsi
    r8 = t60;

    // 0x1424d0892: mov rcx, r8
    rcx = v5839;

    // 0x1424d0895: shr rcx, 0x3c
    rcx = t61;

    // 0x1424d0899: mov r9, r8
    r9 = v5839;

    // 0x1424d089c: shr r9, 0x20
    r9 = t62;

    // 0x1424d08a0: shr r9, cl
    r9 = t63;

    // 0x1424d08ad: xor rcx, rdx
    rcx = t64;

    // 0x1424d08b0: xor r9, r8
    r9 = t65;

    // 0x1424d08b3: imul r9, rsi
    r9 = t66;

    // 0x1424d08b7: xor r9, rax
    r9 = t67;

    // 0x1424d08c4: xor rdx, r9
    rdx = t68;

    // 0x1424d08c7: or rdx, rcx
    rdx = t69;

    // 0x1424d08d4: mov r8, r13
    r8 = v5708;

    // 0x1424d08d7: xor r8, rsi
    r8 = t70;

    // 0x1424d08da: imul r8, rsi
    r8 = t71;

    // 0x1424d08de: mov rcx, r8
    rcx = v5922;

    // 0x1424d08e1: shr rcx, 0x3c
    rcx = t72;

    // 0x1424d08e5: mov r9, r8
    r9 = v5922;

    // 0x1424d08e8: shr r9, 0x20
    r9 = t73;

    // 0x1424d08ec: shr r9, cl
    r9 = t74;

    // 0x1424d08ef: xor r9, r8
    r9 = t75;

    // 0x1424d08f2: imul r9, rsi
    r9 = t76;

    // 0x1424d08f6: xor r9, rax
    r9 = t77;

    // 0x1424d0903: xor rcx, r9
    rcx = t78;

    // 0x1424d0906: mov r10, qword ptr [rbp - 0x68]
    r10 = v2940;

    // 0x1424d090d: mov r8, qword ptr [rbp - 0x28]
    r8 = v3673;

    // 0x1424d0922: sub r12, rdi
    r12 = v6002;

    // 0x1424d092c: imul r12, rsi
    r12 = v6012;

    // 0x1424d0930: or rcx, rdx
    rcx = t79;

    // 0x1424d0938: sete cl
    rcx = t80;

    // 0x1424d093b: and ecx, r8d
    rcx = t81;

    // 0x1424d093e: mov rbx, rcx
    rbx = v6036;

    // 0x1424d094f: mov rsi, r13
    rsi = v5708;

    // 0x1424d0952: xor rsi, rdx
    rsi = t82;

    // 0x1424d0955: imul rsi, rdx
    rsi = t83;

    // 0x1424d0959: mov rcx, rsi
    rcx = v6067;

    // 0x1424d095c: shr rcx, 0x3c
    rcx = t84;

    // 0x1424d0960: mov r8, rsi
    r8 = v6067;

    // 0x1424d0963: shr r8, 0x20
    r8 = t85;

    // 0x1424d0967: shr r8, cl
    r8 = t86;

    // 0x1424d096a: xor r8, rsi
    r8 = t87;

    // 0x1424d096d: imul r8, rdx
    r8 = t88;

    // 0x1424d0971: xor r8, rax
    r8 = t89;

    // 0x1424d097b: mov rax, qword ptr [rbp - 0xc8]
    rax = v4214;

    // 0x1424d0982: add rax, rdi
    rax = v6125;

    // 0x1424d0989: add rdi, r12
    rdi = v6020;

    // 0x1424d098c: mov rax, r8
    rax = v6107;

    // 0x1424d098f: sub rax, rdi
    rax = t90;

    // 0x1424d099c: add r15, rax
    r15 = t91;

    // 0x1424d09a9: mov r14, qword ptr [rbp - 0x78]
    r14 = v3570;

    // 0x1424d09ad: mov rsi, r14
    rsi = v6176;

    // 0x1424d09b0: xor rsi, rdx
    rsi = t92;

    // 0x1424d09b3: imul rsi, rdx
    rsi = t93;

    // 0x1424d09b7: mov rcx, rsi
    rcx = v6187;

    // 0x1424d09ba: shr rcx, 0x3c
    rcx = t94;

    // 0x1424d09be: mov rax, rsi
    rax = v6187;

    // 0x1424d09c1: shr rax, 0x20
    rax = t95;

    // 0x1424d09c5: shr rax, cl
    rax = t96;

    // 0x1424d09d2: mov r9, r14
    r9 = v6176;

    // 0x1424d09d5: xor r9, r8
    r9 = t97;

    // 0x1424d09d8: imul r9, r8
    r9 = t98;

    // 0x1424d09dc: mov rcx, r9
    rcx = v6227;

    // 0x1424d09df: shr rcx, 0x3c
    rcx = t99;

    // 0x1424d09e3: mov r11, r9
    r11 = v6227;

    // 0x1424d09e6: shr r11, 0x20
    r11 = t100;

    // 0x1424d09ea: shr r11, cl
    r11 = t101;

    // 0x1424d09ed: xor rax, rsi
    rax = t102;

    // 0x1424d09f0: imul rax, rdx
    rax = t103;

    // 0x1424d09f4: xor r11, r9
    r11 = t104;

    // 0x1424d09f7: imul r11, r8
    r11 = t105;

    // 0x1424d09fb: xor r11, rax
    r11 = t106;

    // 0x1424d0a08: xor rdx, r11
    rdx = t107;

    // 0x1424d0a15: mov r8, r14
    r8 = v6176;

    // 0x1424d0a18: xor r8, rsi
    r8 = t108;

    // 0x1424d0a1b: imul r8, rsi
    r8 = t109;

    // 0x1424d0a1f: mov rcx, r8
    rcx = v6305;

    // 0x1424d0a22: shr rcx, 0x3c
    rcx = t110;

    // 0x1424d0a26: mov r9, r8
    r9 = v6305;

    // 0x1424d0a29: shr r9, 0x20
    r9 = t111;

    // 0x1424d0a2d: shr r9, cl
    r9 = t112;

    // 0x1424d0a30: xor r9, r8
    r9 = t113;

    // 0x1424d0a33: imul r9, rsi
    r9 = t114;

    // 0x1424d0a37: xor r9, rax
    r9 = t115;

    // 0x1424d0a44: xor rcx, r9
    rcx = t116;

    // 0x1424d0a47: imul r15, rbx
    r15 = t117;

    // 0x1424d0a52: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2886;

    // 0x1424d0a59: add rdi, r15
    rdi = t118;

    // 0x1424d0a66: sub r10, rdi
    r10 = t119;

    // 0x1424d0a75: or rcx, rdx
    rcx = t120;

    // 0x1424d0a78: sete dl
    rdx = t121;

    // 0x1424d0a7b: and dl, sil
    rdx = t122;

    // 0x1424d0a88: mov r9, r14
    r9 = v6176;

    // 0x1424d0a8b: xor r9, rsi
    r9 = t123;

    // 0x1424d0a8e: imul r9, rsi
    r9 = t124;

    // 0x1424d0a92: mov rcx, r9
    rcx = v6449;

    // 0x1424d0a95: shr rcx, 0x3c
    rcx = t125;

    // 0x1424d0a99: mov r11, r9
    r11 = v6449;

    // 0x1424d0a9c: shr r11, 0x20
    r11 = t126;

    // 0x1424d0aa0: shr r11, cl
    r11 = t127;

    // 0x1424d0aa3: xor r11, r9
    r11 = t128;

    // 0x1424d0aa6: imul r11, rsi
    r11 = t129;

    // 0x1424d0aaa: xor r11, rax
    r11 = t130;

    // 0x1424d0abf: sete sil
    rsi = t131;

    // 0x1424d0ac8: mov r9, rsi
    r9 = v6512;

    // 0x1424d0adc: mov rsi, r14
    rsi = v6176;

    // 0x1424d0adf: xor rsi, rdx
    rsi = t132;

    // 0x1424d0ae2: imul rsi, rdx
    rsi = t133;

    // 0x1424d0ae6: mov rcx, rsi
    rcx = v6543;

    // 0x1424d0ae9: shr rcx, 0x3c
    rcx = t134;

    // 0x1424d0aed: mov r8, rsi
    r8 = v6543;

    // 0x1424d0af0: shr r8, 0x20
    r8 = t135;

    // 0x1424d0af4: shr r8, cl
    r8 = t136;

    // 0x1424d0af7: xor r8, rsi
    r8 = t137;

    // 0x1424d0afa: imul r8, rdx
    r8 = t138;

    // 0x1424d0afe: xor r8, rax
    r8 = t139;

    // 0x1424d0b05: mov rax, r8
    rax = v6583;

    // 0x1424d0b08: sub rax, rdi
    rax = t140;

    // 0x1424d0b0b: sub rax, r10
    rax = v6603;

    // 0x1424d0b18: add rsi, rax
    rsi = t141;

    // 0x1424d0b2a: add rax, rdi
    rax = v6387;

    // 0x1424d0b37: sub r14, rax
    r14 = t142;

    // 0x1424d0b44: mov r9, r13
    r9 = v5708;

    // 0x1424d0b47: xor r9, r8
    r9 = t143;

    // 0x1424d0b4a: imul r9, r8
    r9 = t144;

    // 0x1424d0b4e: mov rcx, r9
    rcx = v6675;

    // 0x1424d0b51: shr rcx, 0x3c
    rcx = t145;

    // 0x1424d0b55: mov rdx, r9
    rdx = v6675;

    // 0x1424d0b58: shr rdx, 0x20
    rdx = t146;

    // 0x1424d0b5c: shr rdx, cl
    rdx = t147;

    // 0x1424d0b69: mov rax, r13
    rax = v5708;

    // 0x1424d0b6c: xor rax, r11
    rax = t148;

    // 0x1424d0b6f: imul rax, r11
    rax = t149;

    // 0x1424d0b73: mov rcx, rax
    rcx = v6715;

    // 0x1424d0b76: shr rcx, 0x3c
    rcx = t150;

    // 0x1424d0b7a: mov r15, rax
    r15 = v6715;

    // 0x1424d0b7d: shr r15, 0x20
    r15 = t151;

    // 0x1424d0b81: shr r15, cl
    r15 = t152;

    // 0x1424d0b84: xor rdx, r9
    rdx = t153;

    // 0x1424d0b87: imul rdx, r8
    rdx = t154;

    // 0x1424d0b8b: xor r15, rax
    r15 = t155;

    // 0x1424d0b8e: imul r15, r11
    r15 = t156;

    // 0x1424d0b92: xor r15, rdx
    r15 = t157;

    // 0x1424d0b9f: xor rax, r15
    rax = t158;

    // 0x1424d0bac: mov r9, r13
    r9 = v5708;

    // 0x1424d0baf: xor r9, r8
    r9 = t159;

    // 0x1424d0bb2: imul r9, r8
    r9 = t160;

    // 0x1424d0bb6: mov rcx, r9
    rcx = v6793;

    // 0x1424d0bb9: shr rcx, 0x3c
    rcx = t161;

    // 0x1424d0bbd: mov r11, r9
    r11 = v6793;

    // 0x1424d0bc0: shr r11, 0x20
    r11 = t162;

    // 0x1424d0bc4: shr r11, cl
    r11 = t163;

    // 0x1424d0bc7: xor r11, r9
    r11 = t164;

    // 0x1424d0bca: imul r11, r8
    r11 = t165;

    // 0x1424d0bce: xor r11, rdx
    r11 = t166;

    // 0x1424d0bdb: xor r9, r11
    r9 = t167;

    // 0x1424d0be8: mov r11, r13
    r11 = v5708;

    // 0x1424d0beb: xor r11, r8
    r11 = t168;

    // 0x1424d0bee: imul r11, r8
    r11 = t169;

    // 0x1424d0bf2: mov rcx, r11
    rcx = v6860;

    // 0x1424d0bf5: shr rcx, 0x3c
    rcx = t170;

    // 0x1424d0bf9: mov r15, r11
    r15 = v6860;

    // 0x1424d0bfc: shr r15, 0x20
    r15 = t171;

    // 0x1424d0c00: shr r15, cl
    r15 = t172;

    // 0x1424d0c03: or r9, rax
    r9 = t173;

    // 0x1424d0c06: xor r15, r11
    r15 = t174;

    // 0x1424d0c09: imul r15, r8
    r15 = t175;

    // 0x1424d0c0d: xor r15, rdx
    r15 = t176;

    // 0x1424d0c1a: xor rcx, r15
    rcx = t177;

    // 0x1424d0c1d: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2940;

    // 0x1424d0c25: mov r15, qword ptr [rbp - 0x20]
    r15 = v2839;

    // 0x1424d0c3b: or rcx, r9
    rcx = t178;

    // 0x1424d0c43: sete cl
    rcx = t179;

    // 0x1424d0c49: mov r15, rcx
    r15 = v6973;

    // 0x1424d0c56: mov r9, r13
    r9 = v5708;

    // 0x1424d0c59: xor r9, r8
    r9 = t180;

    // 0x1424d0c5c: imul r9, r8
    r9 = t181;

    // 0x1424d0c60: mov rcx, r9
    rcx = v6993;

    // 0x1424d0c63: shr rcx, 0x3c
    rcx = t182;

    // 0x1424d0c67: mov r11, r9
    r11 = v6993;

    // 0x1424d0c6a: shr r11, 0x20
    r11 = t183;

    // 0x1424d0c6e: shr r11, cl
    r11 = t184;

    // 0x1424d0c71: xor r11, r9
    r11 = t185;

    // 0x1424d0c74: imul r11, r8
    r11 = t186;

    // 0x1424d0c78: xor r11, rdx
    r11 = t187;

    // 0x1424d0c7b: sub r11, rdi
    r11 = t188;

    // 0x1424d0c7e: sub r11, r10
    r11 = v7040;

    // 0x1424d0c81: sub r11, rsi
    r11 = v7048;

    // 0x1424d0c84: sub r11, r14
    r11 = v7056;

    // 0x1424d0c91: add rcx, r11
    rcx = t189;

    // 0x1424d0c98: add r12, qword ptr [rbp - 0x70]
    r12 = t190;

    // 0x1424d0c9c: add r12, qword ptr [rbp - 0xd8]
    r12 = v7090;

    // 0x1424d0ca3: add r12, r14
    r12 = v7098;

    // 0x1424d0cb4: add r12, rdx
    r12 = t191;

    // 0x1424d0cb7: add r12, rcx
    r12 = v7120;

    // 0x1424d0cbe: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4227;

    // 0x1424d0cc5: sub rdi, r13
    rdi = t192;

    // 0x1424d0cd3: mov r8, qword ptr [rbp - 0x50]
    r8 = v6036;

    // 0x1424d0cd7: or rdx, r8
    rdx = v7175;

    // 0x1424d0cda: imul rdx, rdi
    rdx = t193;

    // 0x1424d0ce6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5571;

    // 0x1424d0ced: lea rcx, [rdx + r13]
    rcx = t194;

    // 0x1424d0cf1: sub rsi, rcx
    rsi = t195;

    // 0x1424d0cf4: mov r11, qword ptr [rbp - 0x48]
    r11 = v6405;

    // 0x1424d0cfc: add rdx, rsi
    rdx = v7184;

    // 0x1424d0cff: sub rdi, rdx
    rdi = t196;

    // 0x1424d0d02: mov r12, qword ptr [rbp - 0x38]
    r12 = v5601;

    // 0x1424d0d06: mov rdx, r12
    rdx = v7246;

    // 0x1424d0d09: sub rdx, rcx
    rdx = t195;

    // 0x1424d0d0c: add rcx, rsi
    rcx = v7214;

    // 0x1424d0d0f: sub rdx, rsi
    rdx = v7250;

    // 0x1424d0d12: mov rsi, rdi
    rsi = v7238;

    // 0x1424d0d15: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6512;

    // 0x1424d0d20: add rcx, rsi
    rcx = v7258;

    // 0x1424d0d23: sub rdx, rsi
    rdx = v7266;

    // 0x1424d0d26: sub rdi, rsi
    rdi = v7238;

    // 0x1424d0d29: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6945;

    // 0x1424d0d31: add rcx, rdx
    rcx = v7282;

    // 0x1424d0d34: mov rsi, rdi
    rsi = v7298;

    // 0x1424d0d37: sub rsi, rdx
    rsi = v7320;

    // 0x1424d0d3e: add rsi, rcx
    rsi = v7312;

    // 0x1424d0d4e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4240;

    // 0x1424d0d52: sub rdx, r12
    rdx = v7360;

    // 0x1424d0d5f: mov rax, r9
    rax = v7276;

    // 0x1424d0d62: mov r10, r9
    r10 = v7276;

    // 0x1424d0d65: or rax, rcx
    rax = v7372;

    // 0x1424d0d68: imul rax, rdx
    rax = v7362;

    // 0x1424d0d6c: mov rcx, r13
    rcx = v5708;

    // 0x1424d0d6f: sub rcx, r12
    rcx = v7405;

    // 0x1424d0d72: sub rcx, rax
    rcx = t197;

    // 0x1424d0d75: sub rdx, rax
    rdx = t198;

    // 0x1424d0d78: add rax, r12
    rax = v7401;

    // 0x1424d0d7b: mov r9, rbx
    r9 = v7306;

    // 0x1424d0d82: add rax, rcx
    rax = v7431;

    // 0x1424d0d85: sub rdx, rcx
    rdx = v7423;

    // 0x1424d0d93: add rdx, rax
    rdx = v7445;

    // 0x1424d0d9a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4253;

    // 0x1424d0da1: mov r14, rsi
    r14 = v7495;

    // 0x1424d0da4: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5554;

    // 0x1424d0dab: sub r14, rdi
    r14 = v7497;

    // 0x1424d0dae: mov rcx, r8
    rcx = v7175;

    // 0x1424d0db1: or rcx, qword ptr [rbp - 8]
    rcx = t199;

    // 0x1424d0db5: mov rax, r14
    rax = v7501;

    // 0x1424d0db8: imul rax, rcx
    rax = t200;

    // 0x1424d0dbc: mov rbx, rcx
    rbx = v7511;

    // 0x1424d0dbf: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3966;

    // 0x1424d0dc3: sub rcx, rdi
    rcx = v7526;

    // 0x1424d0dc6: sub rcx, rax
    rcx = t201;

    // 0x1424d0dc9: sub r14, rax
    r14 = t202;

    // 0x1424d0dcc: add rax, rdi
    rax = v7520;

    // 0x1424d0dd3: add rax, rcx
    rax = v7552;

    // 0x1424d0dd6: sub r14, rcx
    r14 = v7544;

    // 0x1424d0dd9: or r15, r9
    r15 = v7439;

    // 0x1424d0ddc: mov r8, r10
    r8 = v7392;

    // 0x1424d0ddf: mov rcx, r10
    rcx = v7392;

    // 0x1424d0de2: or rcx, r15
    rcx = v7580;

    // 0x1424d0df1: add r14, rax
    r14 = v7564;

    // 0x1424d0df4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5586;

    // 0x1424d0df8: sub r13, rdx
    r13 = v5708;

    // 0x1424d0dfb: mov rax, r13
    rax = v7634;

    // 0x1424d0e05: imul rax, rbx
    rax = t203;

    // 0x1424d0e09: sub rdi, rdx
    rdi = v7499;

    // 0x1424d0e0c: sub rdi, rax
    rdi = t204;

    // 0x1424d0e0f: sub r13, rax
    r13 = t205;

    // 0x1424d0e12: add rax, rdx
    rax = v7655;

    // 0x1424d0e19: add rax, rdi
    rax = v7683;

    // 0x1424d0e1c: sub r13, rdi
    r13 = v7675;

    // 0x1424d0e23: add r13, rax
    r13 = v7695;

    // 0x1424d0e2d: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3970;

    // 0x1424d0e34: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5539;

    // 0x1424d0e3b: sub r10, rdi
    r10 = v7734;

    // 0x1424d0e3e: mov rax, r10
    rax = v7738;

    // 0x1424d0e41: imul rax, rbx
    rax = t206;

    // 0x1424d0e45: mov rcx, r8
    rcx = v7587;

    // 0x1424d0e48: or rcx, r11
    rcx = v7224;

    // 0x1424d0e4b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3985;

    // 0x1424d0e52: sub rdx, rdi
    rdx = v7761;

    // 0x1424d0e55: sub rdx, rax
    rdx = t207;

    // 0x1424d0e5c: lea rcx, [rax + rdi]
    rcx = v7748;

    // 0x1424d0e60: sub r10, rax
    r10 = t208;

    // 0x1424d0e63: add rcx, rdx
    rcx = v7783;

    // 0x1424d0e66: sub r10, rdx
    r10 = v7785;

    // 0x1424d0e6d: add r10, rcx
    r10 = v7793;

    // 0x1424d0e70: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5571;

    // 0x1424d0e76: mov rcx, rsi
    rcx = v7495;

    // 0x1424d0e7e: mov r8, rdx
    r8 = v7821;

    // 0x1424d0e98: mov r15, r8
    r15 = v7836;

    // 0x1424d0e9b: mov r13, r8
    r13 = v7836;

    // 0x1424d0ea2: mov r8, rsi
    r8 = v7495;

    // 0x1424d0edd: or rdi, r9
    rdi = v7987;

    // 0x1424d0ee4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4253;

    // 0x1424d0f14: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x1424d0f1b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7128;

    // 0x1424d0f22: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7334;

    // 0x1424d0f2d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7476;

    // 0x1424d0f39: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7715;

    // 0x1424d0f4b: mov r10, rcx
    r10 = v8096;

    // 0x1424d0f85: or rdi, r13
    rdi = v8263;

    // 0x1424d0f88: mov r13, qword ptr [rbp - 0x70]
    r13 = v7580;

    // 0x1424d0f8c: mov rax, qword ptr [rbp - 0x80]
    rax = v7372;

    // 0x1424d0f90: or rax, r13
    rax = v8279;

    // 0x1424d0f93: mov r12, qword ptr [rbp - 0xa8]
    r12 = v6512;

    // 0x1424d0f9a: or rax, r12
    rax = v8281;

    // 0x1424d0f9d: mov rcx, rax
    rcx = v8290;

    // 0x1424d0fa0: mov rax, qword ptr [rbp - 0x110]
    rax = v4292;

    // 0x1424d0fa7: sub rax, rdi
    rax = v8299;

    // 0x1424d0faa: imul rax, rcx
    rax = v8301;

    // 0x1424d0fae: add rax, rdi
    rax = v8309;

    // 0x1424d0fb8: mov r9, qword ptr [rbp - 0x118]
    r9 = v3512;

    // 0x1424d0fbf: mov rax, qword ptr [rbp - 0xc0]
    rax = v3970;

    // 0x1424d0fc6: sub r9, rax
    r9 = t209;

    // 0x1424d0fc9: mov r14, qword ptr [rbp - 8]
    r14 = v5984;

    // 0x1424d0fcd: imul r9, r14
    r9 = v8336;

    // 0x1424d0fd1: add r9, rax
    r9 = t210;

    // 0x1424d0fde: add r11, qword ptr [rbp - 0xf8]
    r11 = t211;

    // 0x1424d0fef: imul rdx, r14
    rdx = v8368;

    // 0x1424d0ff3: mov r8, r14
    r8 = v8344;

    // 0x1424d1000: imul r14, rax
    r14 = v8376;

    // 0x1424d1008: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3052;

    // 0x1424d100f: sub rsi, r9
    rsi = t212;

    // 0x1424d1012: mov r15, qword ptr [rbp - 0x48]
    r15 = v6405;

    // 0x1424d1016: or r8, r15
    r8 = v8374;

    // 0x1424d1019: mov rax, qword ptr [rbp - 0x50]
    rax = v6036;

    // 0x1424d101d: or r8, rax
    r8 = t213;

    // 0x1424d1020: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4214;

    // 0x1424d1027: sub rbx, qword ptr [rbp - 0x38]
    rbx = v8421;

    // 0x1424d102b: add r11, rbx
    r11 = t214;

    // 0x1424d102e: imul r11, rax
    r11 = t215;

    // 0x1424d1046: imul rcx, rax
    rcx = t216;

    // 0x1424d104e: imul rax, rsi
    rax = t217;

    // 0x1424d1052: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4253;

    // 0x1424d1059: mov rcx, rdi
    rcx = v8480;

    // 0x1424d105c: sub rcx, r9
    rcx = t218;

    // 0x1424d105f: sub rcx, rax
    rcx = t219;

    // 0x1424d1062: sub rsi, rax
    rsi = t220;

    // 0x1424d1065: add rax, r9
    rax = t221;

    // 0x1424d106c: sub rsi, rcx
    rsi = v8500;

    // 0x1424d106f: add rax, rcx
    rax = v8508;

    // 0x1424d1072: mov r14, qword ptr [rbp - 0x58]
    r14 = v7591;

    // 0x1424d107a: add rax, rsi
    rax = v8528;

    // 0x1424d1084: mov rax, qword ptr [rbp - 0x128]
    rax = v4305;

    // 0x1424d108b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5571;

    // 0x1424d108f: sub rax, rsi
    rax = v8561;

    // 0x1424d1092: mov rcx, r13
    rcx = v8277;

    // 0x1424d1095: or rcx, r8
    rcx = v8414;

    // 0x1424d1098: or rcx, r12
    rcx = v8575;

    // 0x1424d109b: imul rax, rcx
    rax = t222;

    // 0x1424d109f: add rax, rsi
    rax = v8589;

    // 0x1424d10a9: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3548;

    // 0x1424d10b0: sub rdi, rsi
    rdi = t223;

    // 0x1424d10c1: imul rax, rsi
    rax = t224;

    // 0x1424d10c5: sub rax, rdi
    rax = v8628;

    // 0x1424d10cc: add rax, rdi
    rax = v8622;

    // 0x1424d10cf: add rsi, rax
    rsi = v8612;

    // 0x1424d10d9: add rax, rsi
    rax = v8652;

    // 0x1424d10ed: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4318;

    // 0x1424d10f4: imul rax, rsi
    rax = t225;

    // 0x1424d10f8: mov r9, qword ptr [rbp - 0x60]
    r9 = v4482;

    // 0x1424d10fc: sub rsi, r9
    rsi = v8693;

    // 0x1424d10ff: or r8, r12
    r8 = v8414;

    // 0x1424d1102: imul r8, rsi
    r8 = t226;

    // 0x1424d1106: mov rsi, rax
    rsi = v8695;

    // 0x1424d1109: sub rsi, r9
    rsi = v8720;

    // 0x1424d110c: add r9, r8
    r9 = v8716;

    // 0x1424d110f: sub rsi, r8
    rsi = t227;

    // 0x1424d1116: add rsi, r9
    rsi = v8730;

    // 0x1424d1120: mov r9, qword ptr [rbp - 0x138]
    r9 = v4331;

    // 0x1424d1127: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4467;

    // 0x1424d112e: sub r9, rsi
    r9 = v8769;

    // 0x1424d1131: mov r13, qword ptr [rbp - 0x88]
    r13 = v7524;

    // 0x1424d1138: imul r13, r9
    r13 = t228;

    // 0x1424d113c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4041;

    // 0x1424d1143: sub r8, rsi
    r8 = v8787;

    // 0x1424d1146: add rsi, r13
    rsi = v8783;

    // 0x1424d1149: sub r8, r13
    r8 = t229;

    // 0x1424d114c: sub r9, r13
    r9 = t230;

    // 0x1424d1153: add rsi, r8
    rsi = v8797;

    // 0x1424d1156: sub r9, r8
    r9 = v8813;

    // 0x1424d115d: add r9, rsi
    r9 = v8825;

    // 0x1424d1167: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4344;

    // 0x1424d116e: mov r8, qword ptr [rbp - 0x100]
    r8 = v5522;

    // 0x1424d1175: sub rsi, r8
    rsi = v8864;

    // 0x1424d1178: imul rsi, rcx
    rsi = t231;

    // 0x1424d117c: add rsi, r8
    rsi = v8876;

    // 0x1424d1186: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3949;

    // 0x1424d118d: mov r8, qword ptr [rbp - 0x10]
    r8 = v5586;

    // 0x1424d1191: sub r8, rcx
    r8 = t232;

    // 0x1424d11a2: imul rsi, rcx
    rsi = t233;

    // 0x1424d11a6: sub rsi, r8
    rsi = v8917;

    // 0x1424d11ad: add rsi, r8
    rsi = v8911;

    // 0x1424d11b0: sub rax, rsi
    rax = v8695;

    // 0x1424d11b3: sub rax, rcx
    rax = t234;

    // 0x1424d11b6: add rcx, rsi
    rcx = v8899;

    // 0x1424d11b9: mov r9, qword ptr [rbp - 0x18]
    r9 = v6945;

    // 0x1424d11c1: add rcx, rax
    rcx = v8957;

    // 0x1424d11c4: add rax, rsi
    rax = v8933;

    // 0x1424d11ca: mov r13, qword ptr [rbp - 0xe0]
    r13 = v6980;

    // 0x1424d11d5: add rax, rcx
    rax = v8971;

    // 0x1424d11df: add rbx, qword ptr [rbp - 0x78]
    rbx = t235;

    // 0x1424d11e3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5601;

    // 0x1424d11e7: add rcx, r11
    rcx = v8439;

    // 0x1424d11ea: sub rbx, r11
    rbx = t236;

    // 0x1424d11f7: add rax, rbx
    rax = t237;

    // 0x1424d11fe: add rax, rcx
    rax = v9030;

    // 0x1424d1234: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4279;

    // 0x1424d1249: mov rdi, qword ptr [rbp - 8]
    rdi = v8378;

    // 0x1424d124d: mov r11, qword ptr [rbp - 0x40]
    r11 = v8461;

    // 0x1424d1251: sub rdi, r11
    rdi = t238;

    // 0x1424d125e: add rax, rdi
    rax = t239;

    // 0x1424d1265: sub rdi, rax
    rdi = v9144;

    // 0x1424d1272: add rcx, rdi
    rcx = t240;

    // 0x1424d1279: sub rdi, rcx
    rdi = v9166;

    // 0x1424d1286: add rsi, rdi
    rsi = t241;

    // 0x1424d128d: sub rdi, rsi
    rdi = v9188;

    // 0x1424d1290: mov r9, rdi
    r9 = v9210;

    // 0x1424d129d: add rdi, r9
    rdi = t242;

    // 0x1424d12a7: add rdx, r11
    rdx = t243;

    // 0x1424d12aa: add rdx, rax
    rdx = v9242;

    // 0x1424d12ad: add rdx, rcx
    rdx = v9250;

    // 0x1424d12b0: add rdx, rsi
    rdx = v9258;

    // 0x1424d12b3: add rdx, rdi
    rdx = v9266;

    // 0x1424d12c0: add rax, rdx
    rax = t244;

    // 0x1424d12c3: add rax, qword ptr [rbp - 0x20]
    rax = t245;

    // 0x1424d12c7: mov r12, r10
    r12 = v8172;

    // 0x1424d12d1: pop rbp
    rbp = v2057;

    // 0x1403e823c: mov rsp, r12
    rsp = v9300;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8111;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8124;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7624;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8148;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7813;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8313;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8542;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8593;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8672;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8750;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8845;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8880;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9001;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e824c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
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
    *(uint8_t*)0x7fff001fee77 = t253;
    *(uint8_t*)0x7fff001fee76 = t254;
    *(uint8_t*)0x7fff001fee75 = t255;
    *(uint8_t*)0x7fff001fee74 = t256;
    *(uint8_t*)0x7fff001fee73 = t257;
    *(uint8_t*)0x7fff001fee72 = t258;
    *(uint8_t*)0x7fff001fee71 = t259;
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
    *(uint8_t*)0x7fff001fee97 = t260;
    *(uint8_t*)0x7fff001fee96 = t261;
    *(uint8_t*)0x7fff001fee95 = t262;
    *(uint8_t*)0x7fff001fee94 = t263;
    *(uint8_t*)0x7fff001fee93 = t264;
    *(uint8_t*)0x7fff001fee92 = t265;
    *(uint8_t*)0x7fff001fee91 = t266;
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
    *(uint8_t*)0x7fff001feecf = t267;
    *(uint8_t*)0x7fff001feece = t268;
    *(uint8_t*)0x7fff001feecd = t269;
    *(uint8_t*)0x7fff001feecc = t270;
    *(uint8_t*)0x7fff001feecb = t271;
    *(uint8_t*)0x7fff001feeca = t272;
    *(uint8_t*)0x7fff001feec9 = t273;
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
    *(uint8_t*)0x7fff001fee27 = t274;
    *(uint8_t*)0x7fff001fee26 = t275;
    *(uint8_t*)0x7fff001fee25 = t276;
    *(uint8_t*)0x7fff001fee24 = t277;
    *(uint8_t*)0x7fff001fee23 = t278;
    *(uint8_t*)0x7fff001fee22 = t279;
    *(uint8_t*)0x7fff001fee21 = t280;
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
    *(uint8_t*)0x7fff001fef2f = t281;
    *(uint8_t*)0x7fff001fef2e = t282;
    *(uint8_t*)0x7fff001fef2d = t283;
    *(uint8_t*)0x7fff001fef2c = t284;
    *(uint8_t*)0x7fff001fef2b = t285;
    *(uint8_t*)0x7fff001fef2a = t286;
    *(uint8_t*)0x7fff001fef29 = t287;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t288;
    *(uint8_t*)0x7fff001fef3e = t289;
    *(uint8_t*)0x7fff001fef3d = t290;
    *(uint8_t*)0x7fff001fef3c = t291;
    *(uint8_t*)0x7fff001fef3b = t292;
    *(uint8_t*)0x7fff001fef3a = t293;
    *(uint8_t*)0x7fff001fef39 = t294;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t295;
    *(uint8_t*)0x7fff001fef46 = t296;
    *(uint8_t*)0x7fff001fef45 = t297;
    *(uint8_t*)0x7fff001fef44 = t298;
    *(uint8_t*)0x7fff001fef43 = t299;
    *(uint8_t*)0x7fff001fef42 = t300;
    *(uint8_t*)0x7fff001fef41 = t301;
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
    *(uint8_t*)0x7fff001fef67 = t302;
    *(uint8_t*)0x7fff001fef66 = t303;
    *(uint8_t*)0x7fff001fef65 = t304;
    *(uint8_t*)0x7fff001fef64 = t305;
    *(uint8_t*)0x7fff001fef63 = t306;
    *(uint8_t*)0x7fff001fef62 = t307;
    *(uint8_t*)0x7fff001fef61 = t308;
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
    *(uint8_t*)0x7fff001fef97 = t309;
    *(uint8_t*)0x7fff001fef96 = t310;
    *(uint8_t*)0x7fff001fef95 = t311;
    *(uint8_t*)0x7fff001fef94 = t312;
    *(uint8_t*)0x7fff001fef93 = t313;
    *(uint8_t*)0x7fff001fef92 = t314;
    *(uint8_t*)0x7fff001fef91 = t315;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t316;
    *(uint8_t*)0x7fff001fef9e = t317;
    *(uint8_t*)0x7fff001fef9d = t318;
    *(uint8_t*)0x7fff001fef9c = t319;
    *(uint8_t*)0x7fff001fef9b = t320;
    *(uint8_t*)0x7fff001fef9a = t321;
    *(uint8_t*)0x7fff001fef99 = t322;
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
    *(uint8_t*)0x7fff001fefb7 = t323;
    *(uint8_t*)0x7fff001fefb6 = t324;
    *(uint8_t*)0x7fff001fefb5 = t325;
    *(uint8_t*)0x7fff001fefb4 = t326;
    *(uint8_t*)0x7fff001fefb3 = t327;
    *(uint8_t*)0x7fff001fefb2 = t328;
    *(uint8_t*)0x7fff001fefb1 = t329;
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

    // 0x1403dbe3d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14174abc2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14174abd3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424cfe9a: push rbp
    *(uint8_t*)0x7fff001fee37 = t302;
    *(uint8_t*)0x7fff001fee36 = t303;
    *(uint8_t*)0x7fff001fee35 = t304;
    *(uint8_t*)0x7fff001fee34 = t305;
    *(uint8_t*)0x7fff001fee33 = t306;
    *(uint8_t*)0x7fff001fee32 = t307;
    *(uint8_t*)0x7fff001fee31 = t308;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424cfeb7: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfca4027b7a51bc5b;

    // 0x1424cfecb: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x343a2f3af29041e7;

    // 0x1424cfede: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x957203f89a17765c;

    // 0x1424cfee7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2839;

    // 0x1424cfef6: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1424cff09: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfca4027b7a51bc5c;

    // 0x1424cff12: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2886;

    // 0x1424cff22: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x343a2f3af29041e8;

    // 0x1424cff8d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3007;

    // 0x1424cffbb: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3052;

    // 0x1424cffdc: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3107;

    // 0x1424d0060: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d0066: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x3340ae;

    // 0x1424d00a7: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d00b7: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d00c2: cmp esi, edi
    *(bytes<0>*)<sym> = 0x303e55;

    // 0x1424d00e3: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xe5;
    *(uint8_t*)0x7fff001fed1e = 0xed;
    *(uint8_t*)0x7fff001fed1d = 0x4c;
    *(uint8_t*)0x7fff001fed1c = 0xf;
    *(uint8_t*)0x7fff001fed1b = 0x95;
    *(uint8_t*)0x7fff001fed1a = 0x73;
    *(uint8_t*)0x7fff001fed19 = 0x40;
    *(uint64_t*)0x7fff001fed18 = v3512;

    // 0x1424d010d: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t330;
    *(uint8_t*)0x7fff001fece6 = t331;
    *(uint8_t*)0x7fff001fece5 = t332;
    *(uint8_t*)0x7fff001fece4 = t333;
    *(uint8_t*)0x7fff001fece3 = t334;
    *(uint8_t*)0x7fff001fece2 = t335;
    *(uint8_t*)0x7fff001fece1 = t336;
    *(uint64_t*)0x7fff001fece0 = v3548;

    // 0x1424d0125: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t337;
    *(uint8_t*)0x7fff001fedbe = t338;
    *(uint8_t*)0x7fff001fedbd = t339;
    *(uint8_t*)0x7fff001fedbc = t340;
    *(uint8_t*)0x7fff001fedbb = t341;
    *(uint8_t*)0x7fff001fedba = t342;
    *(uint8_t*)0x7fff001fedb9 = t343;
    *(uint64_t*)0x7fff001fedb8 = v3570;

    // 0x1424d0147: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3623;

    // 0x1424d01d0: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v2854;

    // 0x1424d01d7: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3798;

    // 0x1424d01fb: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3673;

    // 0x1424d0209: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3869;

    // 0x1424d021d: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x76;
    *(uint8_t*)0x7fff001fedce = 0x99;
    *(uint8_t*)0x7fff001fedcd = 0xb3;
    *(uint8_t*)0x7fff001fedcc = 0x7c;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x14;
    *(uint8_t*)0x7fff001fedc9 = 0x41;
    *(uint64_t*)0x7fff001fedc8 = v2940;

    // 0x1424d023b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3932;

    // 0x1424d0249: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t344;
    *(uint8_t*)0x7fff001fecee = t345;
    *(uint8_t*)0x7fff001feced = t346;
    *(uint8_t*)0x7fff001fecec = t347;
    *(uint8_t*)0x7fff001feceb = t348;
    *(uint8_t*)0x7fff001fecea = t349;
    *(uint8_t*)0x7fff001fece9 = t350;
    *(uint64_t*)0x7fff001fece8 = v3949;

    // 0x1424d026a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t351;
    *(uint8_t*)0x7fff001fed76 = t352;
    *(uint8_t*)0x7fff001fed75 = t353;
    *(uint8_t*)0x7fff001fed74 = t354;
    *(uint8_t*)0x7fff001fed73 = t355;
    *(uint8_t*)0x7fff001fed72 = t356;
    *(uint8_t*)0x7fff001fed71 = t357;
    *(uint64_t*)0x7fff001fed70 = v3970;

    // 0x1424d027f: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t358;
    *(uint8_t*)0x7fff001fed2e = t359;
    *(uint8_t*)0x7fff001fed2d = t360;
    *(uint8_t*)0x7fff001fed2c = t361;
    *(uint8_t*)0x7fff001fed2b = t362;
    *(uint8_t*)0x7fff001fed2a = t363;
    *(uint8_t*)0x7fff001fed29 = t364;
    *(uint64_t*)0x7fff001fed28 = v3985;

    // 0x1424d02a5: mov ecx, esi
    *(bytes<0>*)<sym> = t365;

    // 0x1424d02ad: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t366;
    *(uint8_t*)0x7fff001fed66 = t367;
    *(uint8_t*)0x7fff001fed65 = t368;
    *(uint8_t*)0x7fff001fed64 = t369;
    *(uint8_t*)0x7fff001fed63 = t370;
    *(uint8_t*)0x7fff001fed62 = t371;
    *(uint8_t*)0x7fff001fed61 = t372;
    *(uint64_t*)0x7fff001fed60 = v4041;

    // 0x1424d02b7: add edi, ecx
    *(bytes<0>*)<sym> = t373;

    // 0x1424d02bf: mov edx, eax
    *(bytes<0>*)<sym> = t374;

    // 0x1424d02c1: and edx, r10d
    *(bytes<0>*)<sym> = t375;

    // 0x1424d02c7: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t376;
    *(uint8_t*)0x7fff001fedde = t377;
    *(uint8_t*)0x7fff001feddd = t378;
    *(uint8_t*)0x7fff001feddc = t379;
    *(uint8_t*)0x7fff001feddb = t380;
    *(uint8_t*)0x7fff001fedda = t381;
    *(uint8_t*)0x7fff001fedd9 = t382;
    *(uint64_t*)0x7fff001fedd8 = v3966;

    // 0x1424d02cb: lea ecx, [r9 + rax]
    *(bytes<0>*)<sym> = t383;

    // 0x1424d02cf: and ecx, r10d
    *(bytes<0>*)<sym> = t384;

    // 0x1424d02d2: add r9d, eax
    *(bytes<0>*)<sym> = t385;

    // 0x1424d02d5: add r9d, 0x10
    *(bytes<0>*)<sym> = t386;

    // 0x1424d02d9: and r9d, r10d
    *(bytes<0>*)<sym> = t387;

    // 0x1424d02e4: mov ebx, eax
    *(bytes<0>*)<sym> = t388;

    // 0x1424d02e6: and ebx, r10d
    *(bytes<0>*)<sym> = t389;

    // 0x1424d02f5: cmp edx, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x1424d02fb: add esi, r12d
    *(bytes<0>*)<sym> = t391;

    // 0x1424d02fe: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t392;

    // 0x1424d0301: and edx, r15d
    *(bytes<0>*)<sym> = t393;

    // 0x1424d0304: cmp r9d, ecx
    *(bytes<0>*)<sym> = t394;

    // 0x1424d0307: adc eax, esi
    *(bytes<0>*)<sym> = t395;

    // 0x1424d030c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x1c;
    *(uint8_t*)0x7fff001fed6e = 0xef;
    *(uint8_t*)0x7fff001fed6d = 0xca;
    *(uint8_t*)0x7fff001fed6c = 0x3c;
    *(uint8_t*)0x7fff001fed6b = 0x38;
    *(uint8_t*)0x7fff001fed6a = 0x7;
    *(uint8_t*)0x7fff001fed69 = 0xb5;
    *(uint64_t*)0x7fff001fed68 = v4214;

    // 0x1424d0317: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t396;
    *(uint8_t*)0x7fff001fed9e = t397;
    *(uint8_t*)0x7fff001fed9d = t398;
    *(uint8_t*)0x7fff001fed9c = t399;
    *(uint8_t*)0x7fff001fed9b = t400;
    *(uint8_t*)0x7fff001fed9a = t401;
    *(uint8_t*)0x7fff001fed99 = t402;
    *(uint64_t*)0x7fff001fed98 = v4227;

    // 0x1424d0322: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t403;
    *(uint8_t*)0x7fff001fedf6 = t404;
    *(uint8_t*)0x7fff001fedf5 = t405;
    *(uint8_t*)0x7fff001fedf4 = t406;
    *(uint8_t*)0x7fff001fedf3 = t407;
    *(uint8_t*)0x7fff001fedf2 = t408;
    *(uint8_t*)0x7fff001fedf1 = t409;
    *(uint64_t*)0x7fff001fedf0 = v4240;

    // 0x1424d032a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v4253;

    // 0x1424d0335: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t410;
    *(uint8_t*)0x7fff001feda6 = t411;
    *(uint8_t*)0x7fff001feda5 = t412;
    *(uint8_t*)0x7fff001feda4 = t413;
    *(uint8_t*)0x7fff001feda3 = t414;
    *(uint8_t*)0x7fff001feda2 = t415;
    *(uint8_t*)0x7fff001feda1 = t416;
    *(uint64_t*)0x7fff001feda0 = v4266;

    // 0x1424d0343: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v4279;

    // 0x1424d0351: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t417;
    *(uint8_t*)0x7fff001fed26 = t418;
    *(uint8_t*)0x7fff001fed25 = t419;
    *(uint8_t*)0x7fff001fed24 = t420;
    *(uint8_t*)0x7fff001fed23 = t421;
    *(uint8_t*)0x7fff001fed22 = t422;
    *(uint8_t*)0x7fff001fed21 = t423;
    *(uint64_t*)0x7fff001fed20 = v4292;

    // 0x1424d035f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t424;
    *(uint8_t*)0x7fff001fed0e = t425;
    *(uint8_t*)0x7fff001fed0d = t426;
    *(uint8_t*)0x7fff001fed0c = t427;
    *(uint8_t*)0x7fff001fed0b = t428;
    *(uint8_t*)0x7fff001fed0a = t429;
    *(uint8_t*)0x7fff001fed09 = t430;
    *(uint64_t*)0x7fff001fed08 = v4305;

    // 0x1424d036d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t431;
    *(uint8_t*)0x7fff001fed06 = t432;
    *(uint8_t*)0x7fff001fed05 = t433;
    *(uint8_t*)0x7fff001fed04 = t434;
    *(uint8_t*)0x7fff001fed03 = t435;
    *(uint8_t*)0x7fff001fed02 = t436;
    *(uint8_t*)0x7fff001fed01 = t437;
    *(uint64_t*)0x7fff001fed00 = v4318;

    // 0x1424d037b: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t438;
    *(uint8_t*)0x7fff001fecfe = t439;
    *(uint8_t*)0x7fff001fecfd = t440;
    *(uint8_t*)0x7fff001fecfc = t441;
    *(uint8_t*)0x7fff001fecfb = t442;
    *(uint8_t*)0x7fff001fecfa = t443;
    *(uint8_t*)0x7fff001fecf9 = t444;
    *(uint64_t*)0x7fff001fecf8 = v4331;

    // 0x1424d0389: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t445;
    *(uint8_t*)0x7fff001fecf6 = t446;
    *(uint8_t*)0x7fff001fecf5 = t447;
    *(uint8_t*)0x7fff001fecf4 = t448;
    *(uint8_t*)0x7fff001fecf3 = t449;
    *(uint8_t*)0x7fff001fecf2 = t450;
    *(uint8_t*)0x7fff001fecf1 = t451;
    *(uint64_t*)0x7fff001fecf0 = v4344;

    // 0x1424d03a2: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001ff00f = 0xe5;
    *(uint8_t*)0x7fff001ff00e = 0xed;
    *(uint8_t*)0x7fff001ff00d = 0x4c;
    *(uint8_t*)0x7fff001ff00c = 0xf;
    *(uint8_t*)0x7fff001ff00b = 0x95;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0x40;
    *(uint64_t*)0x7fff001ff008 = v4361;

    // 0x1424d03af: shl edi, 0xc
    *(bytes<0>*)<sym> = t452;

    // 0x1424d03bd: or eax, edi
    *(bytes<0>*)<sym> = t453;

    // 0x1424d03c4: and ecx, edi
    *(bytes<0>*)<sym> = t454;

    // 0x1424d03ce: cmp ecx, edx
    *(bytes<0>*)<sym> = t455;

    // 0x1424d03d5: cmp ebx, edx
    *(bytes<0>*)<sym> = t456;

    // 0x1424d03e5: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4467;

    // 0x1424d03fa: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4482;

    // 0x1424d0403: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t457;

    // 0x1424d040c: and edx, r12d
    *(bytes<0>*)<sym> = t458;

    // 0x1424d040f: or edx, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x1424d0411: add edx, eax
    *(bytes<0>*)<sym> = t460;

    // 0x1424d04e4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4792;

    // 0x1424d0602: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5140;

    // 0x1424d075a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5522;

    // 0x1424d0773: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5539;

    // 0x1424d0788: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5554;

    // 0x1424d07a1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5571;

    // 0x1424d07b3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5586;

    // 0x1424d07c5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5601;

    // 0x1424d07f5: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001fecd7 = 0x8d;
    *(uint8_t*)0x7fff001fecd6 = 0xd6;
    *(uint8_t*)0x7fff001fecd5 = 0xb4;
    *(uint8_t*)0x7fff001fecd4 = 0x27;
    *(uint8_t*)0x7fff001fecd3 = 0x60;
    *(uint8_t*)0x7fff001fecd2 = 0x60;
    *(uint8_t*)0x7fff001fecd1 = 0xc1;
    *(uint64_t*)0x7fff001fecd0 = v5235;

    // 0x1424d080f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc47812565bb39554;

    // 0x1424d0914: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5984;

    // 0x1424d093b: and ecx, r8d
    *(bytes<0>*)<sym> = t461;

    // 0x1424d0941: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t462;
    *(uint8_t*)0x7fff001fede6 = t463;
    *(uint8_t*)0x7fff001fede5 = t464;
    *(uint8_t*)0x7fff001fede4 = t465;
    *(uint8_t*)0x7fff001fede3 = t466;
    *(uint8_t*)0x7fff001fede2 = t467;
    *(uint8_t*)0x7fff001fede1 = t468;
    *(uint64_t*)0x7fff001fede0 = v6036;

    // 0x1424d0974: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t469;
    *(uint8_t*)0x7fff001fed3e = t470;
    *(uint8_t*)0x7fff001fed3d = t471;
    *(uint8_t*)0x7fff001fed3c = t472;
    *(uint8_t*)0x7fff001fed3b = t473;
    *(uint8_t*)0x7fff001fed3a = t474;
    *(uint8_t*)0x7fff001fed39 = t475;
    *(uint64_t*)0x7fff001fed38 = v6107;

    // 0x1424d0985: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x1c;
    *(uint8_t*)0x7fff001fee0e = 0xef;
    *(uint8_t*)0x7fff001fee0d = 0xca;
    *(uint8_t*)0x7fff001fee0c = 0x3c;
    *(uint8_t*)0x7fff001fee0b = 0x38;
    *(uint8_t*)0x7fff001fee0a = 0x7;
    *(uint8_t*)0x7fff001fee09 = 0xb5;
    *(uint64_t*)0x7fff001fee08 = v6127;

    // 0x1424d0a4b: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t476;
    *(uint8_t*)0x7fff001fedc6 = t477;
    *(uint8_t*)0x7fff001fedc5 = t478;
    *(uint8_t*)0x7fff001fedc4 = t479;
    *(uint8_t*)0x7fff001fedc3 = t480;
    *(uint8_t*)0x7fff001fedc2 = t481;
    *(uint8_t*)0x7fff001fedc1 = t482;
    *(uint64_t*)0x7fff001fedc0 = v6361;

    // 0x1424d0a6d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6405;

    // 0x1424d0ab7: cmp r11, rcx
    *(bytes<0>*)<sym> = t483;

    // 0x1424d0acb: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6512;

    // 0x1424d0b01: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t484;
    *(uint8_t*)0x7fff001fedbe = t485;
    *(uint8_t*)0x7fff001fedbd = t486;
    *(uint8_t*)0x7fff001fedbc = t487;
    *(uint8_t*)0x7fff001fedbb = t488;
    *(uint8_t*)0x7fff001fedba = t489;
    *(uint8_t*)0x7fff001fedb9 = t490;
    *(uint64_t*)0x7fff001fedb8 = v6583;

    // 0x1424d0b23: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6633;

    // 0x1424d0c33: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6945;

    // 0x1424d0cba: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t491;
    *(uint8_t*)0x7fff001fee16 = t492;
    *(uint8_t*)0x7fff001fee15 = t493;
    *(uint8_t*)0x7fff001fee14 = t494;
    *(uint8_t*)0x7fff001fee13 = t495;
    *(uint8_t*)0x7fff001fee12 = t496;
    *(uint8_t*)0x7fff001fee11 = t497;
    *(uint64_t*)0x7fff001fee10 = v7128;

    // 0x1424d0d41: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t498;
    *(uint8_t*)0x7fff001fed9e = t499;
    *(uint8_t*)0x7fff001fed9d = t500;
    *(uint8_t*)0x7fff001fed9c = t501;
    *(uint8_t*)0x7fff001fed9b = t502;
    *(uint8_t*)0x7fff001fed9a = t503;
    *(uint8_t*)0x7fff001fed99 = t504;
    *(uint64_t*)0x7fff001fed98 = v7334;

    // 0x1424d0d5b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7372;

    // 0x1424d0d88: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6980;

    // 0x1424d0d96: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t505;
    *(uint8_t*)0x7fff001fedf6 = t506;
    *(uint8_t*)0x7fff001fedf5 = t507;
    *(uint8_t*)0x7fff001fedf4 = t508;
    *(uint8_t*)0x7fff001fedf3 = t509;
    *(uint8_t*)0x7fff001fedf2 = t510;
    *(uint8_t*)0x7fff001fedf1 = t511;
    *(uint64_t*)0x7fff001fedf0 = v7476;

    // 0x1424d0de5: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7580;

    // 0x1424d0ded: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7591;

    // 0x1424d0dfe: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t512;
    *(uint8_t*)0x7fff001fedae = t513;
    *(uint8_t*)0x7fff001fedad = t514;
    *(uint8_t*)0x7fff001fedac = t515;
    *(uint8_t*)0x7fff001fedab = t516;
    *(uint8_t*)0x7fff001fedaa = t517;
    *(uint8_t*)0x7fff001feda9 = t518;
    *(uint64_t*)0x7fff001feda8 = v7524;

    // 0x1424d0e26: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t519;
    *(uint8_t*)0x7fff001feda6 = t520;
    *(uint8_t*)0x7fff001feda5 = t521;
    *(uint8_t*)0x7fff001feda4 = t522;
    *(uint8_t*)0x7fff001feda3 = t523;
    *(uint8_t*)0x7fff001feda2 = t524;
    *(uint8_t*)0x7fff001feda1 = t525;
    *(uint64_t*)0x7fff001feda0 = v7715;

    // 0x1424d0eb8: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d0ec1: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1424d0ef7: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d0f01: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d0f11: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0xffe80000;

    // 0x1424d0f1f: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t526;
    *(uint8_t*)0x7fff001fee46 = t527;
    *(uint8_t*)0x7fff001fee45 = t528;
    *(uint8_t*)0x7fff001fee44 = t529;
    *(uint8_t*)0x7fff001fee43 = t530;
    *(uint8_t*)0x7fff001fee42 = t531;
    *(uint8_t*)0x7fff001fee41 = t532;
    *(uint64_t*)0x7fff001fee40 = v8098;

    // 0x1424d0f29: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t533;
    *(uint8_t*)0x7fff001fee4e = t534;
    *(uint8_t*)0x7fff001fee4d = t535;
    *(uint8_t*)0x7fff001fee4c = t536;
    *(uint8_t*)0x7fff001fee4b = t537;
    *(uint8_t*)0x7fff001fee4a = t538;
    *(uint8_t*)0x7fff001fee49 = t539;
    *(uint64_t*)0x7fff001fee48 = v8111;

    // 0x1424d0f31: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t540;
    *(uint8_t*)0x7fff001fee76 = t541;
    *(uint8_t*)0x7fff001fee75 = t542;
    *(uint8_t*)0x7fff001fee74 = t543;
    *(uint8_t*)0x7fff001fee73 = t544;
    *(uint8_t*)0x7fff001fee72 = t545;
    *(uint8_t*)0x7fff001fee71 = t546;
    *(uint64_t*)0x7fff001fee70 = v8124;

    // 0x1424d0f35: mov qword ptr [rcx + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = t547;
    *(uint8_t*)0x7fff001fee8e = t548;
    *(uint8_t*)0x7fff001fee8d = t549;
    *(uint8_t*)0x7fff001fee8c = t550;
    *(uint8_t*)0x7fff001fee8b = t551;
    *(uint8_t*)0x7fff001fee8a = t552;
    *(uint8_t*)0x7fff001fee89 = t553;
    *(uint64_t*)0x7fff001fee88 = v7624;

    // 0x1424d0f40: mov qword ptr [rcx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t554;
    *(uint8_t*)0x7fff001fee96 = t555;
    *(uint8_t*)0x7fff001fee95 = t556;
    *(uint8_t*)0x7fff001fee94 = t557;
    *(uint8_t*)0x7fff001fee93 = t558;
    *(uint8_t*)0x7fff001fee92 = t559;
    *(uint8_t*)0x7fff001fee91 = t560;
    *(uint64_t*)0x7fff001fee90 = v8148;

    // 0x1424d0f44: mov qword ptr [rcx + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t561;
    *(uint8_t*)0x7fff001feece = t562;
    *(uint8_t*)0x7fff001feecd = t563;
    *(uint8_t*)0x7fff001feecc = t564;
    *(uint8_t*)0x7fff001feecb = t565;
    *(uint8_t*)0x7fff001feeca = t566;
    *(uint8_t*)0x7fff001feec9 = t567;
    *(uint64_t*)0x7fff001feec8 = v7813;

    // 0x1424d0f59: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3e80000;

    // 0x1424d0fb1: mov qword ptr [r10 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t568;
    *(uint8_t*)0x7fff001fef2e = t569;
    *(uint8_t*)0x7fff001fef2d = t570;
    *(uint8_t*)0x7fff001fef2c = t571;
    *(uint8_t*)0x7fff001fef2b = t572;
    *(uint8_t*)0x7fff001fef2a = t573;
    *(uint8_t*)0x7fff001fef29 = t574;
    *(uint64_t*)0x7fff001fef28 = v8313;

    // 0x1424d1004: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = 0x80;
    *(uint8_t*)0x7fff001fee2e = 0xd;
    *(uint8_t*)0x7fff001fee2d = 0x71;
    *(uint8_t*)0x7fff001fee2c = 0xd1;
    *(uint8_t*)0x7fff001fee2b = 0xaf;
    *(uint8_t*)0x7fff001fee2a = 0x8;
    *(uint8_t*)0x7fff001fee29 = 0x1e;
    *(uint64_t*)0x7fff001fee28 = v8378;

    // 0x1424d104a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t575;
    *(uint8_t*)0x7fff001fedf6 = t576;
    *(uint8_t*)0x7fff001fedf5 = t577;
    *(uint8_t*)0x7fff001fedf4 = t578;
    *(uint8_t*)0x7fff001fedf3 = t579;
    *(uint8_t*)0x7fff001fedf2 = t580;
    *(uint8_t*)0x7fff001fedf1 = t581;
    *(uint64_t*)0x7fff001fedf0 = v8461;

    // 0x1424d107d: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t582;
    *(uint8_t*)0x7fff001fef36 = t583;
    *(uint8_t*)0x7fff001fef35 = t584;
    *(uint8_t*)0x7fff001fef34 = t585;
    *(uint8_t*)0x7fff001fef33 = t586;
    *(uint8_t*)0x7fff001fef32 = t587;
    *(uint8_t*)0x7fff001fef31 = t588;
    *(uint64_t*)0x7fff001fef30 = v8542;

    // 0x1424d10a2: mov qword ptr [r10 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t589;
    *(uint8_t*)0x7fff001fef3e = t590;
    *(uint8_t*)0x7fff001fef3d = t591;
    *(uint8_t*)0x7fff001fef3c = t592;
    *(uint8_t*)0x7fff001fef3b = t593;
    *(uint8_t*)0x7fff001fef3a = t594;
    *(uint8_t*)0x7fff001fef39 = t595;
    *(uint64_t*)0x7fff001fef38 = v8593;

    // 0x1424d10dc: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t596;
    *(uint8_t*)0x7fff001fef46 = t597;
    *(uint8_t*)0x7fff001fef45 = t598;
    *(uint8_t*)0x7fff001fef44 = t599;
    *(uint8_t*)0x7fff001fef43 = t600;
    *(uint8_t*)0x7fff001fef42 = t601;
    *(uint8_t*)0x7fff001fef41 = t602;
    *(uint64_t*)0x7fff001fef40 = v8672;

    // 0x1424d1119: mov qword ptr [r10 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t603;
    *(uint8_t*)0x7fff001fef66 = t604;
    *(uint8_t*)0x7fff001fef65 = t605;
    *(uint8_t*)0x7fff001fef64 = t606;
    *(uint8_t*)0x7fff001fef63 = t607;
    *(uint8_t*)0x7fff001fef62 = t608;
    *(uint8_t*)0x7fff001fef61 = t609;
    *(uint64_t*)0x7fff001fef60 = v8750;

    // 0x1424d1160: mov qword ptr [r10 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t610;
    *(uint8_t*)0x7fff001fef96 = t611;
    *(uint8_t*)0x7fff001fef95 = t612;
    *(uint8_t*)0x7fff001fef94 = t613;
    *(uint8_t*)0x7fff001fef93 = t614;
    *(uint8_t*)0x7fff001fef92 = t615;
    *(uint8_t*)0x7fff001fef91 = t616;
    *(uint64_t*)0x7fff001fef90 = v8845;

    // 0x1424d117f: mov qword ptr [r10 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t617;
    *(uint8_t*)0x7fff001fef9e = t618;
    *(uint8_t*)0x7fff001fef9d = t619;
    *(uint8_t*)0x7fff001fef9c = t620;
    *(uint8_t*)0x7fff001fef9b = t621;
    *(uint8_t*)0x7fff001fef9a = t622;
    *(uint8_t*)0x7fff001fef99 = t623;
    *(uint64_t*)0x7fff001fef98 = v8880;

    // 0x1424d11d8: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t624;
    *(uint8_t*)0x7fff001fefb6 = t625;
    *(uint8_t*)0x7fff001fefb5 = t626;
    *(uint8_t*)0x7fff001fefb4 = t627;
    *(uint8_t*)0x7fff001fefb3 = t628;
    *(uint8_t*)0x7fff001fefb2 = t629;
    *(uint8_t*)0x7fff001fefb1 = t630;
    *(uint64_t*)0x7fff001fefb0 = v9001;

    // 0x1424d1201: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t631;
    *(uint8_t*)0x7fff001fefde = t632;
    *(uint8_t*)0x7fff001fefdd = t633;
    *(uint8_t*)0x7fff001fefdc = t634;
    *(uint8_t*)0x7fff001fefdb = t635;
    *(uint8_t*)0x7fff001fefda = t636;
    *(uint8_t*)0x7fff001fefd9 = t637;
    *(uint64_t*)0x7fff001fefd8 = v9060;

    // 0x1424d1223: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x32;
    *(uint8_t*)0x7fff001fefe6 = 0xf4;
    *(uint8_t*)0x7fff001fefe5 = 0x55;
    *(uint8_t*)0x7fff001fefe4 = 0x53;
    *(uint8_t*)0x7fff001fefe3 = 0x7d;
    *(uint8_t*)0x7fff001fefe2 = 0x8c;
    *(uint8_t*)0x7fff001fefe1 = 0x37;
    *(uint64_t*)0x7fff001fefe0 = v9090;

    // 0x1424d1242: mov qword ptr [r10 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x41;
    *(uint8_t*)0x7fff001fefe9 = 0xa3;
    *(uint64_t*)0x7fff001fefe8 = v9121;

    // 0x1403e823f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x82;
    *(uint64_t*)0x7fff001fee38 = 0x1403e8244;

    // 0x1403e824c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x82;
    *(uint64_t*)0x7fff001feff8 = 0x1403e8250;

    // 0xe5ed4c0f957340ae: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t638;
    *(uint8_t*)0xe5ed4c0f957340ae = t638;

    // 0xe5ed4c0f957340b0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t639;
    *(uint8_t*)0xe5ed4c0f957340ae = t639;

    // 0xe5ed4c0f957340b2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t640;
    *(uint8_t*)0xe5ed4c0f957340ae = t640;

    // 0xe5ed4c0f957340b4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t641;
    *(uint8_t*)0xe5ed4c0f957340ae = t641;

    // 0xe5ed4c0f957340b6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t642;
    *(uint8_t*)0xe5ed4c0f957340ae = t642;

    // 0xe5ed4c0f957340b8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t643;
    *(uint8_t*)0xe5ed4c0f957340ae = t643;

    // 0xe5ed4c0f957340ba: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t644;
    *(uint8_t*)0xe5ed4c0f957340ae = t644;

    // 0xe5ed4c0f957340bc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t645;
    *(uint8_t*)0xe5ed4c0f957340ae = t645;

    // 0xe5ed4c0f957340be: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t646;
    *(uint8_t*)0xe5ed4c0f957340ae = t646;

    // 0xe5ed4c0f957340c0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t647;
    *(uint8_t*)0xe5ed4c0f957340ae = t647;

    // 0xe5ed4c0f957340c2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t648;
    *(uint8_t*)0xe5ed4c0f957340ae = t648;

    // 0xe5ed4c0f957340c4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t649;
    *(uint8_t*)0xe5ed4c0f957340ae = t649;

    // 0xe5ed4c0f957340c6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t650;
    *(uint8_t*)0xe5ed4c0f957340ae = t650;

    // 0xe5ed4c0f957340c8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t651;
    *(uint8_t*)0xe5ed4c0f957340ae = t651;

    // 0xe5ed4c0f957340ca: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t652;
    *(uint8_t*)0xe5ed4c0f957340ae = t652;

    // 0xe5ed4c0f957340cc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t653;
    *(uint8_t*)0xe5ed4c0f957340ae = t653;

    // 0xe5ed4c0f957340ce: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t654;
    *(uint8_t*)0xe5ed4c0f957340ae = t654;

    // 0xe5ed4c0f957340d0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t655;
    *(uint8_t*)0xe5ed4c0f957340ae = t655;

    // 0xe5ed4c0f957340d2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t656;
    *(uint8_t*)0xe5ed4c0f957340ae = t656;

    // 0xe5ed4c0f957340d4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t657;
    *(uint8_t*)0xe5ed4c0f957340ae = t657;

    // 0xe5ed4c0f957340d6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t658;
    *(uint8_t*)0xe5ed4c0f957340ae = t658;

    // 0xe5ed4c0f957340d8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t659;
    *(uint8_t*)0xe5ed4c0f957340ae = t659;

    // 0xe5ed4c0f957340da: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t660;
    *(uint8_t*)0xe5ed4c0f957340ae = t660;

    // 0xe5ed4c0f957340dc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t661;
    *(uint8_t*)0xe5ed4c0f957340ae = t661;

    // 0xe5ed4c0f957340de: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t662;
    *(uint8_t*)0xe5ed4c0f957340ae = t662;

    // 0xe5ed4c0f957340e0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t663;
    *(uint8_t*)0xe5ed4c0f957340ae = t663;

    // 0xe5ed4c0f957340e2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t664;
    *(uint8_t*)0xe5ed4c0f957340ae = t664;

    // 0xe5ed4c0f957340e4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t665;
    *(uint8_t*)0xe5ed4c0f957340ae = t665;

    // 0xe5ed4c0f957340e6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t666;
    *(uint8_t*)0xe5ed4c0f957340ae = t666;

    // 0xe5ed4c0f957340e8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t667;
    *(uint8_t*)0xe5ed4c0f957340ae = t667;

    // 0xe5ed4c0f957340ea: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t668;
    *(uint8_t*)0xe5ed4c0f957340ae = t668;

    // 0xe5ed4c0f957340ec: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t669;
    *(uint8_t*)0xe5ed4c0f957340ae = t669;

    // 0xe5ed4c0f957340ee: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t670;
    *(uint8_t*)0xe5ed4c0f957340ae = t670;

    // 0xe5ed4c0f957340f0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t671;
    *(uint8_t*)0xe5ed4c0f957340ae = t671;

    // 0xe5ed4c0f957340f2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t672;
    *(uint8_t*)0xe5ed4c0f957340ae = t672;

    // 0xe5ed4c0f957340f4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t673;
    *(uint8_t*)0xe5ed4c0f957340ae = t673;

    // 0xe5ed4c0f957340f6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t674;
    *(uint8_t*)0xe5ed4c0f957340ae = t674;

    // 0xe5ed4c0f957340f8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t675;
    *(uint8_t*)0xe5ed4c0f957340ae = t675;

    // 0xe5ed4c0f957340fa: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t676;
    *(uint8_t*)0xe5ed4c0f957340ae = t676;

    // 0xe5ed4c0f957340fc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t677;
    *(uint8_t*)0xe5ed4c0f957340ae = t677;

    // 0xe5ed4c0f957340fe: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t678;
    *(uint8_t*)0xe5ed4c0f957340ae = t678;

    // 0xe5ed4c0f95734100: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t679;
    *(uint8_t*)0xe5ed4c0f957340ae = t679;

    // 0xe5ed4c0f95734102: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t680;
    *(uint8_t*)0xe5ed4c0f957340ae = t680;
```
