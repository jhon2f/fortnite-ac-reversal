# Devirtualized pseudocode — chain driver_14048375c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048375c` |
| seed | `0xef208082ce47c05c` |
| insns_emulated | `1183` |
| expected_insns | `1039` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1047 |
| raw mem_writes | 1460 |
| stmts after lifting | 2507 |
| constant-only writes before fold | 1551 |
| constant-only writes after fold  | 1551 |
| byte-stores coalesced | 152 |
| stmts killed by DCE | 842 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3907 ^ v3903)
    t2 = (v3909 * v3903)
    t3 = (v3920 >> 0x3c)
    t4 = (v3929 >> 0x20)
    t5 = (v3931 >> (zext<64>(extract<7:0>(v3922)) & 0x3f))
    t6 = (v3938 ^ v3916)
    t7 = (v3964 * v3903)
    t8 = (v3979 ^ v3977)
    t9 = (v3983 * v3977)
   t10 = (v3994 >> 0x3c)
   t11 = (v4003 >> 0x20)
   t12 = (v4005 >> (zext<64>(extract<7:0>(v3996)) & 0x3f))
   t13 = (v4012 ^ v3990)
   t14 = (v4028 ^ v4026)
   t15 = (v4030 * v4026)
   t16 = (v4041 >> 0x3c)
   t17 = (v4050 >> 0x20)
   t18 = (v4052 >> (zext<64>(extract<7:0>(v4043)) & 0x3f))
   t19 = (v4019 * v3977)
   t20 = (v4059 ^ v4037)
   t21 = (v4070 * v4026)
   t22 = (v4077 ^ v4066)
   t23 = (v4090 ^ v4088)
   t24 = (v4092 * v4088)
   t25 = (v4103 >> 0x3c)
   t26 = (v4112 >> 0x20)
   t27 = (v4114 >> (zext<64>(extract<7:0>(v4105)) & 0x3f))
   t28 = (v4128 ^ v4081)
   t29 = (v4121 ^ v4099)
   t30 = (v4137 * v4088)
   t31 = (v4144 ^ v4066)
   t32 = (v4155 ^ v4148)
   t33 = (v3975 ^ v4066)
   t34 = (v4208 + v4190)
   t35 = (v4157 | v4130)
   t36 = concat(0x0, ((v4230 == 1) ? 0x1 : 0x0))
   t37 = (v4236 ^ v4234)
   t38 = (v4238 * v4234)
   t39 = (v4249 >> 0x3c)
   t40 = (v4258 >> 0x20)
   t41 = (v4260 >> (zext<64>(extract<7:0>(v4251)) & 0x3f))
   t42 = (v4267 ^ v4245)
   t43 = (v4274 * v4234)
   t44 = (v4281 ^ v4066)
   t45 = concat(0x0, ((v4300 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4306)
   t47 = (v4329 ^ v4325)
   t48 = (v4331 * v4325)
   t49 = (v4342 >> 0x3c)
   t50 = (v4351 >> 0x20)
   t51 = (v4353 >> (zext<64>(extract<7:0>(v4344)) & 0x3f))
   t52 = (v4369 ^ v4367)
   t53 = (v4373 * v4367)
   t54 = (v4384 >> 0x3c)
   t55 = (v4393 >> 0x20)
   t56 = (v4395 >> (zext<64>(extract<7:0>(v4386)) & 0x3f))
   t57 = (v4360 ^ v4338)
   t58 = (v4409 * v4325)
   t59 = (v4402 ^ v4380)
   t60 = (v4420 * v4367)
   t61 = (v4210 * v4307)
   t62 = (v4457 - v4431)
   t63 = (v4416 ^ v4427)
   t64 = (v4478 ^ v4471)
   t65 = concat(0x0, ((v4492 == 0) ? 0x1 : 0x0))
   t66 = (v4509 ^ v4507)
   t67 = (v4511 * v4507)
   t68 = (v4522 >> 0x3c)
   t69 = (v4531 >> 0x20)
   t70 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t71 = (v4540 ^ v4518)
   t72 = (v4547 * v4507)
   t73 = (v4554 ^ v4427)
   t74 = (v4565 ^ v4558)
   t75 = concat(0x0, ((v4579 == 0) ? 0x1 : 0x0))
   t76 = (v4574 | v4487)
   t77 = concat(extract<63:8>(v4518), ((v4599 == 1) ? 0x1 : 0x0))
   t78 = (v4605 ^ v4603)
   t79 = (v4609 * v4603)
   t80 = (v4620 >> 0x3c)
   t81 = (v4629 >> 0x20)
   t82 = (v4631 >> (zext<64>(extract<7:0>(v4622)) & 0x3f))
   t83 = (v4638 ^ v4616)
   t84 = (v4645 * v4603)
   t85 = (v4652 ^ v4427)
   t86 = concat(0x0, ((v4692 == 0) ? 0x1 : 0x0))
   t87 = concat(0x0, ((v4692 == 1) ? 0x1 : 0x0))
   t88 = (v4713 ^ v4711)
   t89 = (v4715 * v4711)
   t90 = (v4726 >> 0x3c)
   t91 = (v4735 >> 0x20)
   t92 = (v4737 >> (zext<64>(extract<7:0>(v4728)) & 0x3f))
   t93 = (v4744 ^ v4722)
   t94 = (v4771 * v4711)
   t95 = (v4778 ^ v4427)
   t96 = (v4808 - v4800)
   t97 = (v4818 + v4810)
   t98 = (v5082 - v4832)
   t99 = (v5286 - v4832)
  t100 = (v5355 + v5307)
  t101 = (v5452 - v5444)
  t102 = (v5801 - v4832)
  t103 = (v5835 + v5827)
  t104 = (v5444 + v2794)
  t105 = (v5861 + v5853)
  t106 = (v5939 & v5941)
  t107 = (v5943 + v5943)
  t108 = (v5937 + v5941)
  t109 = (v5958 - v5950)
  t110 = (v5970 >> 0x26)
  t111 = (v5941 >> 0x26)
  t112 = zext<?>(v5990)
  t113 = (v5921 * v4307)
  t114 = (v6022 * v6024)
  t115 = (v6024 - v5929)
  t116 = (v6030 - v5998)
  t117 = (v6038 + v6046)
  t118 = (v6026 + v6082)
  t119 = (v6090 - v5998)
  t120 = (v5979 & v6118)
  t121 = (v5960 & v6118)
  t122 = (v6134 >> 0x27)
  t123 = (v5981 >> 0x27)
  t124 = zext<?>(v6158)
  t125 = (v5962 & v6118)
  t126 = zext<?>(v6182)
  t127 = (v6183 << 0x27)
  t128 = (v6191 | v6167)
  t129 = (v6082 + v6198)
  t130 = (v6205 - v5998)
  t131 = (v5929 + v5998)
  t132 = (v6299 + v6291)
  t133 = concat(extract<63:8>(v6325), 0x1)
  t134 = concat(extract<63:8>(v6325), 0x0)
  t135 = concat(0x0, (((v4692 == 0) ? 0x1 : 0x0) | v4591))
  t136 = concat(0x0, (0x1 | v4504))
  t137 = concat(0x0, ((0x1 | v4504) | (((v4692 == 0) ? 0x1 : 0x0) | v4591)))
  t138 = concat(0x0, (((0x1 | v4504) | (((v4692 == 0) ? 0x1 : 0x0) | v4591)) & 0xf3))
  t139 = zext<?>(v6472)
  t140 = (v6489 * v6482)
  t141 = (v6497 * v6495)
  t142 = extract<127:64>((zext<?>(v6497) * 0x46320848ed22ca0a))
  t143 = (v6500 + v6491)
  t144 = (v6499 + v6512)
  t145 = ((v6522 + v6504) + zext<?>(v6516))
  t146 = (v6587 * v6589)
  t147 = (v6589 - v5937)
  t148 = (v6591 - v5937)
  t149 = (v6714 ^ v6710)
  t150 = (v6716 * v6710)
  t151 = (v6727 >> 0x3c)
  t152 = (v6736 >> 0x20)
  t153 = (v6738 >> (zext<64>(extract<7:0>(v6729)) & 0x3f))
  t154 = (v6745 ^ v6723)
  t155 = (v6761 ^ v6759)
  t156 = (v6763 * v6759)
  t157 = (v6774 >> 0x3c)
  t158 = (v6783 >> 0x20)
  t159 = (v6785 >> (zext<64>(extract<7:0>(v6776)) & 0x3f))
  t160 = (v6752 * v6710)
  t161 = (v6792 ^ v6770)
  t162 = (v6803 * v6759)
  t163 = (v6810 ^ v6799)
  t164 = (v6821 ^ v6814)
  t165 = (v6830 * v6823)
  t166 = (v6836 * v6823)
  t167 = (v6842 | v2850)
  t168 = (v6851 | v6844)
  t169 = (v6860 | v6853)
  t170 = (v6617 + v6869)
  t171 = (v6198 + v6869)
  t172 = (v6871 + v6838)
  t173 = (v6895 * v6887)
  t174 = (v6838 - v6902)
  t175 = (v6879 + v6906)
  t176 = (v6926 - v6902)
  t177 = (v6902 + v6832)
  t178 = (v6958 + v6950)
  t179 = (v7080 * v6712)
  t180 = (v7088 + v7084)
  t181 = (v7098 ^ v6814)
  t182 = (v7109 * v7107)
  t183 = (v7115 * v7100)
  t184 = (v7122 + v7111)
  t185 = (v7148 + v7140)
  t186 = (v7227 * v7229)
  t187 = (v7258 * v6482)
  t188 = (v7266 * v7264)
  t189 = extract<127:64>((zext<?>(v7266) * 0xcee896119ef3d2a))
  t190 = (v7269 + v7260)
  t191 = (v7273 + v7283)
  t192 = ((v7293 + v7275) + zext<?>(v7287))
  t193 = (v7360 * v7362)
  t194 = (v7449 * v6482)
  t195 = (v7457 * v7455)
  t196 = extract<127:64>((zext<?>(v7457) * 0x1d4ae172d64d9488))
  t197 = (v7460 + v7451)
  t198 = (v7459 + v7472)
  t199 = ((v7482 + v7464) + zext<?>(v7476))
  t200 = (v7547 - v7549)
  t201 = (v7573 - v7565)
  t202 = (v7583 + v7575)
  t203 = (v7597 - v7565)
  t204 = (v7619 - v7565)
  t205 = (v7647 + v7645)
  t206 = (v7661 - v7565)
  t207 = (v7697 + v7695)
  t208 = (v7565 + v2794)
  t209 = (v7739 + v7731)
  t210 = (v7772 * v7774)
  t211 = (v7780 * v7774)
  t212 = (v7786 + v7782)
  t213 = (v7815 + v7807)
  t214 = (v7837 + v7829)
  t215 = (v7859 + v7851)
  t216 = (v7776 + v3115)
  t217 = (v7913 + v7905)
  t218 = (v7915 + v5875)
  t219 = extract<63:56>(v2048)
  t220 = extract<55:48>(v2048)
  t221 = extract<47:40>(v2048)
  t222 = extract<39:32>(v2048)
  t223 = extract<31:24>(v2048)
  t224 = extract<23:16>(v2048)
  t225 = extract<15:8>(v2048)
  t226 = extract<63:56>(v2050)
  t227 = extract<55:48>(v2050)
  t228 = extract<47:40>(v2050)
  t229 = extract<39:32>(v2050)
  t230 = extract<31:24>(v2050)
  t231 = extract<23:16>(v2050)
  t232 = extract<15:8>(v2050)
  t233 = extract<63:56>(v2054)
  t234 = extract<55:48>(v2054)
  t235 = extract<47:40>(v2054)
  t236 = extract<39:32>(v2054)
  t237 = extract<31:24>(v2054)
  t238 = extract<23:16>(v2054)
  t239 = extract<15:8>(v2054)
  t240 = extract<63:56>(v2058)
  t241 = extract<55:48>(v2058)
  t242 = extract<47:40>(v2058)
  t243 = extract<39:32>(v2058)
  t244 = extract<31:24>(v2058)
  t245 = extract<23:16>(v2058)
  t246 = extract<15:8>(v2058)
  t247 = extract<63:56>(v2056)
  t248 = extract<55:48>(v2056)
  t249 = extract<47:40>(v2056)
  t250 = extract<39:32>(v2056)
  t251 = extract<31:24>(v2056)
  t252 = extract<23:16>(v2056)
  t253 = extract<15:8>(v2056)
  t254 = extract<63:56>(v2051)
  t255 = extract<55:48>(v2051)
  t256 = extract<47:40>(v2051)
  t257 = extract<39:32>(v2051)
  t258 = extract<31:24>(v2051)
  t259 = extract<23:16>(v2051)
  t260 = extract<15:8>(v2051)
  t261 = extract<63:56>(v2053)
  t262 = extract<55:48>(v2053)
  t263 = extract<47:40>(v2053)
  t264 = extract<39:32>(v2053)
  t265 = extract<31:24>(v2053)
  t266 = extract<23:16>(v2053)
  t267 = extract<15:8>(v2053)
  t268 = extract<63:56>(v2055)
  t269 = extract<55:48>(v2055)
  t270 = extract<47:40>(v2055)
  t271 = extract<39:32>(v2055)
  t272 = extract<31:24>(v2055)
  t273 = extract<23:16>(v2055)
  t274 = extract<15:8>(v2055)
  t275 = extract<63:56>(v2057)
  t276 = extract<55:48>(v2057)
  t277 = extract<47:40>(v2057)
  t278 = extract<39:32>(v2057)
  t279 = extract<31:24>(v2057)
  t280 = extract<23:16>(v2057)
  t281 = extract<15:8>(v2057)
  t282 = extract<63:56>(v2403)
  t283 = extract<55:48>(v2403)
  t284 = extract<47:40>(v2403)
  t285 = extract<39:32>(v2403)
  t286 = extract<31:24>(v2403)
  t287 = extract<23:16>(v2403)
  t288 = extract<15:8>(v2403)
  t289 = extract<63:56>(v2059)
  t290 = extract<55:48>(v2059)
  t291 = extract<47:40>(v2059)
  t292 = extract<39:32>(v2059)
  t293 = extract<31:24>(v2059)
  t294 = extract<23:16>(v2059)
  t295 = extract<15:8>(v2059)
  t296 = extract<63:56>(v2049)
  t297 = extract<55:48>(v2049)
  t298 = extract<47:40>(v2049)
  t299 = extract<39:32>(v2049)
  t300 = extract<31:24>(v2049)
  t301 = extract<23:16>(v2049)
  t302 = extract<15:8>(v2049)
  t303 = extract<63:56>(v2807)
  t304 = extract<55:48>(v2807)
  t305 = extract<47:40>(v2807)
  t306 = extract<39:32>(v2807)
  t307 = extract<31:24>(v2807)
  t308 = extract<23:16>(v2807)
  t309 = extract<15:8>(v2807)
  t310 = extract<63:56>(v3076)
  t311 = extract<55:48>(v3076)
  t312 = extract<47:40>(v3076)
  t313 = extract<39:32>(v3076)
  t314 = extract<31:24>(v3076)
  t315 = extract<23:16>(v3076)
  t316 = extract<15:8>(v3076)
  t317 = extract<63:56>(v3089)
  t318 = extract<55:48>(v3089)
  t319 = extract<47:40>(v3089)
  t320 = extract<39:32>(v3089)
  t321 = extract<31:24>(v3089)
  t322 = extract<23:16>(v3089)
  t323 = extract<15:8>(v3089)
  t324 = extract<63:56>(v3102)
  t325 = extract<55:48>(v3102)
  t326 = extract<47:40>(v3102)
  t327 = extract<39:32>(v3102)
  t328 = extract<31:24>(v3102)
  t329 = extract<23:16>(v3102)
  t330 = extract<15:8>(v3102)
  t331 = extract<63:56>(v3141)
  t332 = extract<55:48>(v3141)
  t333 = extract<47:40>(v3141)
  t334 = extract<39:32>(v3141)
  t335 = extract<31:24>(v3141)
  t336 = extract<23:16>(v3141)
  t337 = extract<15:8>(v3141)
  t338 = extract<63:56>(v3154)
  t339 = extract<55:48>(v3154)
  t340 = extract<47:40>(v3154)
  t341 = extract<39:32>(v3154)
  t342 = extract<31:24>(v3154)
  t343 = extract<23:16>(v3154)
  t344 = extract<15:8>(v3154)
  t345 = extract<63:56>(v3193)
  t346 = extract<55:48>(v3193)
  t347 = extract<47:40>(v3193)
  t348 = extract<39:32>(v3193)
  t349 = extract<31:24>(v3193)
  t350 = extract<23:16>(v3193)
  t351 = extract<15:8>(v3193)
  t352 = extract<63:56>(v4190)
  t353 = extract<55:48>(v4190)
  t354 = extract<47:40>(v4190)
  t355 = extract<39:32>(v4190)
  t356 = extract<31:24>(v4190)
  t357 = extract<23:16>(v4190)
  t358 = extract<15:8>(v4190)
  t359 = (v4285 - v4292)
  t360 = (extract<31:0>(v4304) & extract<31:0>(v4232))
  t361 = extract<63:56>(v4307)
  t362 = extract<55:48>(v4307)
  t363 = extract<47:40>(v4307)
  t364 = extract<39:32>(v4307)
  t365 = extract<31:24>(v4306)
  t366 = extract<23:16>(v4306)
  t367 = extract<15:8>(v4306)
  t368 = (v4663 - v4670)
  t369 = extract<63:56>(v4782)
  t370 = extract<55:48>(v4782)
  t371 = extract<47:40>(v4782)
  t372 = extract<39:32>(v4782)
  t373 = extract<31:24>(v4782)
  t374 = extract<23:16>(v4782)
  t375 = extract<15:8>(v4782)
  t376 = extract<63:56>(v5875)
  t377 = extract<55:48>(v5875)
  t378 = extract<47:40>(v5875)
  t379 = extract<39:32>(v5875)
  t380 = extract<31:24>(v5875)
  t381 = extract<23:16>(v5875)
  t382 = extract<15:8>(v5875)
  t383 = (extract<31:0>(v5972) & extract<31:0>(v5983))
  t384 = (v6127 - v6120)
  t385 = ((extract<31:0>(v6143) + extract<31:0>(v6136)) + zext<?>(v6152))
  t386 = (v6127 - v6167)
  t387 = (v6158 - (v5990 + zext<?>(v6176)))
  t388 = extract<63:56>(v6325)
  t389 = extract<55:48>(v6325)
  t390 = extract<47:40>(v6325)
  t391 = extract<39:32>(v6325)
  t392 = extract<31:24>(v6325)
  t393 = extract<23:16>(v6325)
  t394 = extract<15:8>(v6325)
  t395 = extract<63:56>(v6315)
  t396 = extract<55:48>(v6315)
  t397 = extract<47:40>(v6315)
  t398 = extract<39:32>(v6315)
  t399 = extract<31:24>(v6315)
  t400 = extract<23:16>(v6315)
  t401 = extract<15:8>(v6315)
  t402 = (((0x1 | v4504) | (((v4692 == 0) ? 0x1 : 0x0) | v4591)) & 0xf3)
  t403 = zext<?>(v6471)
  t404 = extract<63:56>(v6691)
  t405 = extract<55:48>(v6691)
  t406 = extract<47:40>(v6691)
  t407 = extract<39:32>(v6691)
  t408 = extract<31:24>(v6691)
  t409 = extract<23:16>(v6691)
  t410 = extract<15:8>(v6691)
  t411 = extract<63:56>(v6972)
  t412 = extract<55:48>(v6972)
  t413 = extract<47:40>(v6972)
  t414 = extract<39:32>(v6972)
  t415 = extract<31:24>(v6972)
  t416 = extract<23:16>(v6972)
  t417 = extract<15:8>(v6972)
  t418 = extract<63:56>(v7208)
  t419 = extract<55:48>(v7208)
  t420 = extract<47:40>(v7208)
  t421 = extract<39:32>(v7208)
  t422 = extract<31:24>(v7208)
  t423 = extract<23:16>(v7208)
  t424 = extract<15:8>(v7208)
  t425 = extract<63:56>(v7239)
  t426 = extract<55:48>(v7239)
  t427 = extract<47:40>(v7239)
  t428 = extract<39:32>(v7239)
  t429 = extract<31:24>(v7239)
  t430 = extract<23:16>(v7239)
  t431 = extract<15:8>(v7239)
  t432 = extract<63:56>(v7753)
  t433 = extract<55:48>(v7753)
  t434 = extract<47:40>(v7753)
  t435 = extract<39:32>(v7753)
  t436 = extract<31:24>(v7753)
  t437 = extract<23:16>(v7753)
  t438 = extract<15:8>(v7753)
  t439 = extract<63:56>(v7995)
  t440 = extract<55:48>(v7995)
  t441 = extract<47:40>(v7995)
  t442 = extract<39:32>(v7995)
  t443 = extract<31:24>(v7995)
  t444 = extract<23:16>(v7995)
  t445 = extract<15:8>(v7995)
  t446 = extract<63:56>(v7971)
  t447 = extract<55:48>(v7971)
  t448 = extract<47:40>(v7971)
  t449 = extract<39:32>(v7971)
  t450 = extract<31:24>(v7971)
  t451 = extract<23:16>(v7971)
  t452 = extract<15:8>(v7971)
  t453 = extract<63:56>(v7993)
  t454 = extract<55:48>(v7993)
  t455 = extract<47:40>(v7993)
  t456 = extract<39:32>(v7993)
  t457 = extract<31:24>(v7993)
  t458 = extract<23:16>(v7993)
  t459 = extract<15:8>(v7993)
  t460 = extract<63:56>(v7979)
  t461 = extract<55:48>(v7979)
  t462 = extract<47:40>(v7979)
  t463 = extract<39:32>(v7979)
  t464 = extract<31:24>(v7979)
  t465 = extract<23:16>(v7979)
  t466 = extract<15:8>(v7979)
  t467 = extract<63:56>(v8011)
  t468 = extract<55:48>(v8011)
  t469 = extract<47:40>(v8011)
  t470 = extract<39:32>(v8011)
  t471 = extract<31:24>(v8011)
  t472 = extract<23:16>(v8011)
  t473 = extract<15:8>(v8011)
  t474 = extract<63:56>(v8009)
  t475 = extract<55:48>(v8009)
  t476 = extract<47:40>(v8009)
  t477 = extract<39:32>(v8009)
  t478 = extract<31:24>(v8009)
  t479 = extract<23:16>(v8009)
  t480 = extract<15:8>(v8009)
  t481 = extract<63:56>(v8228)
  t482 = extract<55:48>(v8228)
  t483 = extract<47:40>(v8228)
  t484 = extract<39:32>(v8228)
  t485 = extract<31:24>(v8228)
  t486 = extract<23:16>(v8228)
  t487 = extract<15:8>(v8228)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410d9a52: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b61786: mov rbp, rsp
    rbp = v2770;

    // 0x140b61790: mov r10, r12
    r10 = v2673;

    // 0x140b61793: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140b6179e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140b617a7: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140b617af: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140b617ef: mov rdi, rdx
    rdi = v2880;

    // 0x140b61800: mov rax, rsi
    rax = v2820;

    // 0x140b61803: mov rdx, r12
    rdx = v2897;

    // 0x140b6182e: mov r11, r8
    r11 = v2948;

    // 0x140b61845: sub rdx, rsi
    rdx = v2972;

    // 0x140b61863: mov rdi, rax
    rdi = v2905;

    // 0x140b6186a: add rcx, rsi
    rcx = v3011;

    // 0x140b6187c: add rcx, r8
    rcx = v3032;

    // 0x140b61886: mov rdx, qword ptr [r10 + 0x30]
    rdx = v2050;

    // 0x140b61891: mov rax, qword ptr [r10 + 0x50]
    rax = v2054;

    // 0x140b6189c: mov rax, qword ptr [r10 + 0x88]
    rax = v2058;

    // 0x140b618aa: mov rax, qword ptr [r10 + 0xc0]
    rax = v2390;

    // 0x140b618b8: mov rax, qword ptr [r10 + 0xf0]
    rax = v2406;

    // 0x140b618c3: mov rax, qword ptr [r10 + 0xf8]
    rax = v2053;

    // 0x140b618d1: mov rax, qword ptr [r10 + 0x150]
    rax = v2403;

    // 0x140b618fb: mov rdx, qword ptr [r10 + 0x170]
    rdx = v2049;

    // 0x140b61940: mov rcx, r12
    rcx = v2897;

    // 0x140b61977: mov r14, r13
    r14 = v3234;

    // 0x140b6197a: xor r14, rbx
    r14 = v3292;

    // 0x140b61981: mov rcx, r14
    rcx = v3303;

    // 0x140b61988: mov r10, r14
    r10 = v3303;

    // 0x140b619b0: mov r14, r13
    r14 = v3234;

    // 0x140b619b3: mov rbx, r13
    rbx = v3234;

    // 0x140b619b6: xor rbx, r11
    rbx = v3353;

    // 0x140b619bd: mov rcx, rbx
    rcx = v3366;

    // 0x140b619c4: mov rax, rbx
    rax = v3366;

    // 0x140b619fd: mov r11, r13
    r11 = v3234;

    // 0x140b61a07: xor r11, r10
    r11 = v3443;

    // 0x140b61a0e: mov rcx, r11
    rcx = v3465;

    // 0x140b61a15: mov rbx, r11
    rbx = v3465;

    // 0x140b61a29: mov r13, rax
    r13 = v3402;

    // 0x140b61a55: mov r11, r14
    r11 = v3355;

    // 0x140b61a58: xor r11, rax
    r11 = v3551;

    // 0x140b61a5f: mov rcx, r11
    rcx = v3562;

    // 0x140b61a66: mov rbx, r11
    rbx = v3562;

    // 0x140b61a9e: imul rcx, rdi
    rcx = v3334;

    // 0x140b61aa5: sub r8, rdx
    r8 = v3657;

    // 0x140b61ab8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2905;

    // 0x140b61abf: add r15, rdx
    r15 = v3693;

    // 0x140b61ac2: mov r8, qword ptr [rbp - 0x20]
    r8 = v2948;

    // 0x140b61aca: add r15, rsi
    r15 = v3701;

    // 0x140b61b13: add rax, rsi
    rax = v3780;

    // 0x140b61b49: mov r10, r9
    r10 = v2822;

    // 0x140b61b4f: mov rsi, rax
    rsi = v3813;

    // 0x140b61b68: imul rdx, rax
    rdx = v3872;

    // 0x140b61b6f: mov rdi, rsi
    rdi = v3893;

    // 0x140b61b7c: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3154;

    // 0x140b61b83: mov rsi, r8
    rsi = v3905;

    // 0x140b61b86: xor rsi, rax
    rsi = t1;

    // 0x140b61b89: imul rsi, rax
    rsi = t2;

    // 0x140b61b8d: mov rcx, rsi
    rcx = v3916;

    // 0x140b61b90: shr rcx, 0x3c
    rcx = t3;

    // 0x140b61b94: mov r11, rsi
    r11 = v3916;

    // 0x140b61b97: shr r11, 0x20
    r11 = t4;

    // 0x140b61b9b: shr r11, cl
    r11 = t5;

    // 0x140b61ba5: xor r11, rsi
    r11 = t6;

    // 0x140b61ba8: imul r11, rax
    r11 = t7;

    // 0x140b61bac: mov rbx, r11
    rbx = v3971;

    // 0x140b61bb9: mov rsi, r8
    rsi = v3905;

    // 0x140b61bbc: mov r9, r8
    r9 = v3905;

    // 0x140b61bbf: xor rsi, rax
    rsi = t8;

    // 0x140b61bc2: imul rsi, rax
    rsi = t9;

    // 0x140b61bc6: mov rcx, rsi
    rcx = v3990;

    // 0x140b61bc9: shr rcx, 0x3c
    rcx = t10;

    // 0x140b61bcd: mov rdx, rsi
    rdx = v3990;

    // 0x140b61bd0: shr rdx, 0x20
    rdx = t11;

    // 0x140b61bd4: shr rdx, cl
    rdx = t12;

    // 0x140b61bd7: xor rdx, rsi
    rdx = t13;

    // 0x140b61be4: mov r11, r9
    r11 = v3981;

    // 0x140b61be7: xor r11, r8
    r11 = t14;

    // 0x140b61bea: imul r11, r8
    r11 = t15;

    // 0x140b61bee: mov rcx, r11
    rcx = v4037;

    // 0x140b61bf1: shr rcx, 0x3c
    rcx = t16;

    // 0x140b61bf5: mov rsi, r11
    rsi = v4037;

    // 0x140b61bf8: shr rsi, 0x20
    rsi = t17;

    // 0x140b61bfc: shr rsi, cl
    rsi = t18;

    // 0x140b61bff: imul rdx, rax
    rdx = t19;

    // 0x140b61c03: xor rsi, r11
    rsi = t20;

    // 0x140b61c06: imul rsi, r8
    rsi = t21;

    // 0x140b61c0a: xor rsi, rdx
    rsi = t22;

    // 0x140b61c17: mov r8, r9
    r8 = v3981;

    // 0x140b61c1a: xor r8, rax
    r8 = t23;

    // 0x140b61c1d: imul r8, rax
    r8 = t24;

    // 0x140b61c21: mov rcx, r8
    rcx = v4099;

    // 0x140b61c24: shr rcx, 0x3c
    rcx = t25;

    // 0x140b61c28: mov r11, r8
    r11 = v4099;

    // 0x140b61c2b: shr r11, 0x20
    r11 = t26;

    // 0x140b61c2f: shr r11, cl
    r11 = t27;

    // 0x140b61c3c: xor rcx, rsi
    rcx = t28;

    // 0x140b61c3f: xor r11, r8
    r11 = t29;

    // 0x140b61c42: imul r11, rax
    r11 = t30;

    // 0x140b61c46: xor r11, rdx
    r11 = t31;

    // 0x140b61c53: xor r8, r11
    r8 = t32;

    // 0x140b61c56: mov r12, r10
    r12 = v3856;

    // 0x140b61c69: xor rbx, rdx
    rbx = t33;

    // 0x140b61c7d: add r14, rbx
    r14 = t34;

    // 0x140b61c82: or r8, rcx
    r8 = t35;

    // 0x140b61c85: sete sil
    rsi = t36;

    // 0x140b61c93: mov r11, r9
    r11 = v3981;

    // 0x140b61c96: xor r11, r8
    r11 = t37;

    // 0x140b61c99: imul r11, r8
    r11 = t38;

    // 0x140b61c9d: mov rcx, r11
    rcx = v4245;

    // 0x140b61ca0: shr rcx, 0x3c
    rcx = t39;

    // 0x140b61ca4: mov rbx, r11
    rbx = v4245;

    // 0x140b61ca7: shr rbx, 0x20
    rbx = t40;

    // 0x140b61cab: shr rbx, cl
    rbx = t41;

    // 0x140b61cae: xor rbx, r11
    rbx = t42;

    // 0x140b61cb1: imul rbx, r8
    rbx = t43;

    // 0x140b61cb5: xor rbx, rdx
    rbx = t44;

    // 0x140b61cca: sete al
    rax = t45;

    // 0x140b61ccd: and eax, esi
    rax = t46;

    // 0x140b61ce0: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3141;

    // 0x140b61ce7: mov r11, rdx
    r11 = v4327;

    // 0x140b61cea: xor r11, rsi
    r11 = t47;

    // 0x140b61ced: imul r11, rsi
    r11 = t48;

    // 0x140b61cf1: mov rcx, r11
    rcx = v4338;

    // 0x140b61cf4: shr rcx, 0x3c
    rcx = t49;

    // 0x140b61cf8: mov r8, r11
    r8 = v4338;

    // 0x140b61cfb: shr r8, 0x20
    r8 = t50;

    // 0x140b61cff: shr r8, cl
    r8 = t51;

    // 0x140b61d0c: mov r15, rdx
    r15 = v4327;

    // 0x140b61d0f: mov rdi, rdx
    rdi = v4327;

    // 0x140b61d12: xor r15, rbx
    r15 = t52;

    // 0x140b61d15: imul r15, rbx
    r15 = t53;

    // 0x140b61d19: mov rcx, r15
    rcx = v4380;

    // 0x140b61d1c: shr rcx, 0x3c
    rcx = t54;

    // 0x140b61d20: mov rdx, r15
    rdx = v4380;

    // 0x140b61d23: shr rdx, 0x20
    rdx = t55;

    // 0x140b61d27: shr rdx, cl
    rdx = t56;

    // 0x140b61d2a: xor r8, r11
    r8 = t57;

    // 0x140b61d2d: imul r8, rsi
    r8 = t58;

    // 0x140b61d31: xor rdx, r15
    rdx = t59;

    // 0x140b61d34: imul rdx, rbx
    rdx = t60;

    // 0x140b61d38: imul r14, rax
    r14 = t61;

    // 0x140b61d3f: mov r9, qword ptr [rbp - 0x10]
    r9 = v2880;

    // 0x140b61d57: sub rsi, r14
    rsi = t62;

    // 0x140b61d5e: xor r8, rdx
    r8 = t63;

    // 0x140b61d6d: xor r11, r8
    r11 = t64;

    // 0x140b61d70: setne al
    rax = t65;

    // 0x140b61d84: mov rbx, rdi
    rbx = v4371;

    // 0x140b61d87: xor rbx, r8
    rbx = t66;

    // 0x140b61d8a: imul rbx, r8
    rbx = t67;

    // 0x140b61d8e: mov rcx, rbx
    rcx = v4518;

    // 0x140b61d91: shr rcx, 0x3c
    rcx = t68;

    // 0x140b61d95: mov r15, rbx
    r15 = v4518;

    // 0x140b61d98: shr r15, 0x20
    r15 = t69;

    // 0x140b61d9c: shr r15, cl
    r15 = t70;

    // 0x140b61d9f: xor r15, rbx
    r15 = t71;

    // 0x140b61da2: imul r15, r8
    r15 = t72;

    // 0x140b61da6: xor r15, rdx
    r15 = t73;

    // 0x140b61db5: xor rcx, r15
    rcx = t74;

    // 0x140b61db8: setne al
    rax = t75;

    // 0x140b61dc2: or rcx, r11
    rcx = t76;

    // 0x140b61dc5: sete bl
    rbx = t77;

    // 0x140b61dd2: mov r11, rdi
    r11 = v4371;

    // 0x140b61dd5: mov r10, rdi
    r10 = v4371;

    // 0x140b61dd8: xor r11, r8
    r11 = t78;

    // 0x140b61ddb: imul r11, r8
    r11 = t79;

    // 0x140b61ddf: mov rcx, r11
    rcx = v4616;

    // 0x140b61de2: shr rcx, 0x3c
    rcx = t80;

    // 0x140b61de6: mov r15, r11
    r15 = v4616;

    // 0x140b61de9: shr r15, 0x20
    r15 = t81;

    // 0x140b61ded: shr r15, cl
    r15 = t82;

    // 0x140b61df0: xor r15, r11
    r15 = t83;

    // 0x140b61df3: imul r15, r8
    r15 = t84;

    // 0x140b61dfa: xor r15, rdx
    r15 = t85;

    // 0x140b61e0e: setne dil
    rdi = t86;

    // 0x140b61e19: sete al
    rax = t87;

    // 0x140b61e2a: mov r11, r10
    r11 = v4607;

    // 0x140b61e2d: xor r11, r8
    r11 = t88;

    // 0x140b61e30: imul r11, r8
    r11 = t89;

    // 0x140b61e34: mov rcx, r11
    rcx = v4722;

    // 0x140b61e37: shr rcx, 0x3c
    rcx = t90;

    // 0x140b61e3b: mov rbx, r11
    rbx = v4722;

    // 0x140b61e3e: shr rbx, 0x20
    rbx = t91;

    // 0x140b61e42: shr rbx, cl
    rbx = t92;

    // 0x140b61e45: mov rcx, rax
    rcx = v4707;

    // 0x140b61e51: xor rbx, r11
    rbx = t93;

    // 0x140b61e54: imul rbx, r8
    rbx = t94;

    // 0x140b61e58: xor rbx, rdx
    rbx = t95;

    // 0x140b61e62: add rsi, r14
    rsi = v4431;

    // 0x140b61e65: mov rax, rbx
    rax = v4782;

    // 0x140b61e68: sub rax, rsi
    rax = t96;

    // 0x140b61e75: add r13, rax
    r13 = t97;

    // 0x140b61e7c: add r13, rsi
    r13 = v4800;

    // 0x140b61e89: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3128;

    // 0x140b61e8d: mov rax, rbx
    rax = v4842;

    // 0x140b61e90: xor rax, rsi
    rax = v4840;

    // 0x140b61e97: mov rcx, rax
    rcx = v4853;

    // 0x140b61e9e: mov rdx, rax
    rdx = v4853;

    // 0x140b61eb5: mov r11, rbx
    r11 = v4842;

    // 0x140b61eb8: mov r15, rbx
    r15 = v4842;

    // 0x140b61ebb: xor r11, r8
    r11 = v4889;

    // 0x140b61ec2: mov rcx, r11
    rcx = v4902;

    // 0x140b61ec9: mov rax, r11
    rax = v4902;

    // 0x140b61eeb: mov r8, rbx
    r8 = v4842;

    // 0x140b61eee: xor r8, rsi
    r8 = v4953;

    // 0x140b61ef5: mov rcx, r8
    rcx = v4964;

    // 0x140b61efc: mov r11, r8
    r11 = v4964;

    // 0x140b61f52: sub r8, r13
    r8 = t98;

    // 0x140b61f59: mov r10, r8
    r10 = v5092;

    // 0x140b61f6c: mov r11, rbx
    r11 = v4842;

    // 0x140b61f6f: xor r11, rsi
    r11 = v5107;

    // 0x140b61f76: mov rcx, r11
    rcx = v5118;

    // 0x140b61f7d: mov rbx, r11
    rbx = v5118;

    // 0x140b61fa9: mov r11, rdx
    r11 = v5191;

    // 0x140b61fb6: mov rsi, r15
    rsi = v4893;

    // 0x140b61fb9: xor rsi, rdx
    rsi = v5195;

    // 0x140b61fc0: mov rcx, rsi
    rcx = v5206;

    // 0x140b61fc7: mov rdi, rsi
    rdi = v5206;

    // 0x140b61fd8: mov rbx, r11
    rbx = v5237;

    // 0x140b61fed: mov rdx, rdi
    rdx = v5268;

    // 0x140b61ff0: sub rdx, r13
    rdx = t99;

    // 0x140b61ffa: sub rdx, r10
    rdx = v5288;

    // 0x140b62007: mov r11, r15
    r11 = v4893;

    // 0x140b6200a: xor r11, rsi
    r11 = v5315;

    // 0x140b62011: mov rcx, r11
    rcx = v5326;

    // 0x140b62018: mov rax, r11
    rax = v5326;

    // 0x140b6202c: add r14, rdx
    r14 = t100;

    // 0x140b62040: mov rsi, r15
    rsi = v4893;

    // 0x140b62043: xor rsi, rdx
    rsi = v5376;

    // 0x140b6204a: mov rcx, rsi
    rcx = v5387;

    // 0x140b62051: mov r11, rsi
    r11 = v5387;

    // 0x140b62069: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2948;

    // 0x140b62074: add rdx, r13
    rdx = v4832;

    // 0x140b62081: sub r8, rdx
    r8 = t101;

    // 0x140b620b4: mov rbx, r15
    rbx = v4893;

    // 0x140b620b7: mov rsi, r15
    rsi = v4893;

    // 0x140b620ba: xor rbx, r11
    rbx = v5502;

    // 0x140b620c1: mov rcx, rbx
    rcx = v5515;

    // 0x140b620c8: mov r15, rbx
    r15 = v5515;

    // 0x140b620dc: mov r9, qword ptr [rbp - 0x50]
    r9 = v3715;

    // 0x140b620e0: mov r12, qword ptr [rbp - 0x48]
    r12 = v3792;

    // 0x140b62111: mov r11, rsi
    r11 = v5506;

    // 0x140b62114: xor r11, r9
    r11 = v5595;

    // 0x140b6211b: mov rcx, r11
    rcx = v5606;

    // 0x140b62122: mov rbx, r11
    rbx = v5606;

    // 0x140b62136: mov r15, qword ptr [rbp - 0x40]
    r15 = v3945;

    // 0x140b62177: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3234;

    // 0x140b6217e: xor r9, rax
    r9 = v5707;

    // 0x140b62185: mov rcx, r9
    rcx = v5718;

    // 0x140b6218c: mov rdi, r9
    rdi = v5718;

    // 0x140b621b4: mov rax, rdi
    rax = v5783;

    // 0x140b621b7: sub rax, r13
    rax = t102;

    // 0x140b621ba: sub rax, qword ptr [rbp - 0xe8]
    rax = v5803;

    // 0x140b621c1: sub rax, r14
    rax = v5811;

    // 0x140b621c4: sub rax, r8
    rax = v5819;

    // 0x140b621d1: add rcx, rax
    rcx = t103;

    // 0x140b621d4: add rdx, qword ptr [rbp - 0xe0]
    rdx = t104;

    // 0x140b621db: add rdx, r8
    rdx = v5845;

    // 0x140b621e8: add rax, rdx
    rax = t105;

    // 0x140b621ef: add rax, rcx
    rax = v5863;

    // 0x140b6220e: mov rax, qword ptr [rbp - 0x18]
    rax = v2905;

    // 0x140b62229: mov r12, qword ptr [rbp - 0x110]
    r12 = v3102;

    // 0x140b62230: mov rcx, r12
    rcx = v5937;

    // 0x140b62233: mov rax, qword ptr [rbp - 0x118]
    rax = v3089;

    // 0x140b6223a: and rcx, rax
    rcx = t106;

    // 0x140b6223d: add rcx, rcx
    rcx = t107;

    // 0x140b62240: lea r11, [r12 + rax]
    r11 = t108;

    // 0x140b62244: mov rbx, r11
    rbx = v5958;

    // 0x140b62247: sub r11, rcx
    r11 = t109;

    // 0x140b6224a: mov r9, r12
    r9 = v5937;

    // 0x140b6224d: shr r9, 0x26
    r9 = t110;

    // 0x140b62251: mov r10, rax
    r10 = v5941;

    // 0x140b62254: mov r13, rax
    r13 = v5941;

    // 0x140b62257: shr rax, 0x26
    rax = t111;

    // 0x140b6225b: and r9d, eax
    r9 = t112;

    // 0x140b6225e: imul r14, qword ptr [rbp - 0xc0]
    r14 = t113;

    // 0x140b62266: mov rax, qword ptr [rbp - 0xa8]
    rax = v4753;

    // 0x140b6226d: or rax, qword ptr [rbp - 0xb0]
    rax = v4439;

    // 0x140b62282: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2807;

    // 0x140b62286: imul rsi, rdx
    rsi = t114;

    // 0x140b6228a: sub rdx, r8
    rdx = t115;

    // 0x140b6228d: sub rdx, r14
    rdx = t116;

    // 0x140b6229a: add rdx, rdi
    rdx = t117;

    // 0x140b6229d: mov rcx, rdx
    rcx = v6048;

    // 0x140b622a4: mov rax, qword ptr [rbp - 0x10]
    rax = v5237;

    // 0x140b622a8: or rax, qword ptr [rbp - 0x68]
    rax = v5064;

    // 0x140b622b3: add rsi, rdi
    rsi = t118;

    // 0x140b622b6: sub rsi, r14
    rsi = t119;

    // 0x140b622b9: sub rsi, rcx
    rsi = v6098;

    // 0x140b622ca: and r10, r15
    r10 = t120;

    // 0x140b622cd: and rbx, r15
    rbx = t121;

    // 0x140b622d0: mov rax, r12
    rax = v5937;

    // 0x140b622d3: shr rax, 0x27
    rax = t122;

    // 0x140b622d7: shr r13, 0x27
    r13 = t123;

    // 0x140b622de: adc r13d, eax
    r13 = t124;

    // 0x140b622e1: and r11, r15
    r11 = t125;

    // 0x140b622e7: sbb r13d, r9d
    r13 = t126;

    // 0x140b622ea: shl r13, 0x27
    r13 = t127;

    // 0x140b622ee: or r13, r11
    r13 = t128;

    // 0x140b622f1: add rdi, r13
    rdi = t129;

    // 0x140b622f4: sub rdi, r14
    rdi = t130;

    // 0x140b622f7: add r8, r14
    r8 = t131;

    // 0x140b622fa: sub rdi, rcx
    rdi = v6213;

    // 0x140b622fd: sub rdx, rcx
    rdx = v6048;

    // 0x140b62300: add r8, rcx
    r8 = v6221;

    // 0x140b62303: sub rdi, rsi
    rdi = v6229;

    // 0x140b62306: sub rdx, rsi
    rdx = v6237;

    // 0x140b62309: add r8, rsi
    r8 = v6245;

    // 0x140b6230c: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5462;

    // 0x140b62317: sub rdx, rdi
    rdx = v6261;

    // 0x140b6231a: add r8, rdi
    r8 = v6269;

    // 0x140b62327: add rax, r8
    rax = t132;

    // 0x140b6232a: mov r14, qword ptr [rbp - 0x38]
    r14 = v5754;

    // 0x140b62332: add rax, rdx
    rax = v6301;

    // 0x140b62335: mov r15, qword ptr [rbp - 0x108]
    r15 = v2792;

    // 0x140b6233c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5875;

    // 0x140b62347: mov cl, byte ptr [rbp - 0x40]
    rcx = t133;

    // 0x140b6234a: or cl, byte ptr [rbp - 1]
    rcx = t133;

    // 0x140b6234d: or cl, byte ptr [rbp - 0x48]
    rcx = t133;

    // 0x140b62350: mov rax, qword ptr [rbp - 0x20]
    rax = v2948;

    // 0x140b62354: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5042;

    // 0x140b6235d: and cl, al
    rcx = t134;

    // 0x140b6236f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4164;

    // 0x140b62373: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4694;

    // 0x140b6237a: or dl, byte ptr [rbp - 0xa0]
    rdx = t135;

    // 0x140b62380: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2850;

    // 0x140b62389: or bl, byte ptr [rbp - 0x88]
    rbx = t136;

    // 0x140b6238f: or bl, dl
    rbx = t137;

    // 0x140b62396: and bl, cl
    rbx = t138;

    // 0x140b62398: mov rcx, rsi
    rcx = v6369;

    // 0x140b623a1: movzx esi, bl
    rsi = t139;

    // 0x140b623a4: or rsi, rcx
    rsi = v6473;

    // 0x140b623a7: or rsi, rax
    rsi = v6475;

    // 0x140b623b4: imul rcx, rsi
    rcx = t140;

    // 0x140b623c2: mov rax, rsi
    rax = v6482;

    // 0x140b623c5: mul rdx
    rax = t141;
    rdx = t142;

    // 0x140b623c8: add rdx, rcx
    rdx = t143;

    // 0x140b623d5: add rax, rcx
    rax = t144;

    // 0x140b623e2: adc rcx, rdx
    rcx = t145;

    // 0x140b623e5: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3040;

    // 0x140b623f0: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2998;

    // 0x140b623fe: add rdx, rdi
    rdx = v6540;

    // 0x140b62401: add rdx, rcx
    rdx = v6534;

    // 0x140b62416: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3076;

    // 0x140b6241d: imul rax, rcx
    rax = t146;

    // 0x140b62421: sub rcx, r12
    rcx = t147;

    // 0x140b62424: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6004;

    // 0x140b6242c: sub rax, r12
    rax = t148;

    // 0x140b6242f: mov r9, r12
    r9 = v5937;

    // 0x140b62432: sub rax, rdx
    rax = v6609;

    // 0x140b62435: sub rcx, rdx
    rcx = v6595;

    // 0x140b62438: add rdx, r12
    rdx = v5937;

    // 0x140b6243b: mov r12, qword ptr [rbp - 0x60]
    r12 = v6064;

    // 0x140b62443: add rdx, rax
    rdx = v6635;

    // 0x140b62446: sub rcx, rax
    rcx = v6627;

    // 0x140b62449: mov rax, r14
    rax = v6309;

    // 0x140b6244c: mov rbx, r10
    rbx = v6277;

    // 0x140b6244f: or rax, r10
    rax = v6277;

    // 0x140b6245a: add rcx, rdx
    rcx = v6649;

    // 0x140b6246b: mov r11, qword ptr [rbp - 0x90]
    r11 = v3141;

    // 0x140b62472: mov rax, r11
    rax = v6712;

    // 0x140b62475: xor rax, rdx
    rax = t149;

    // 0x140b62478: imul rax, rdx
    rax = t150;

    // 0x140b6247c: mov rcx, rax
    rcx = v6723;

    // 0x140b6247f: shr rcx, 0x3c
    rcx = t151;

    // 0x140b62483: mov rdi, rax
    rdi = v6723;

    // 0x140b62486: shr rdi, 0x20
    rdi = t152;

    // 0x140b6248a: shr rdi, cl
    rdi = t153;

    // 0x140b6248d: xor rdi, rax
    rdi = t154;

    // 0x140b6249a: mov r10, r11
    r10 = v6712;

    // 0x140b6249d: xor r10, r8
    r10 = t155;

    // 0x140b624a0: imul r10, r8
    r10 = t156;

    // 0x140b624a4: mov rcx, r10
    rcx = v6770;

    // 0x140b624a7: shr rcx, 0x3c
    rcx = t157;

    // 0x140b624ab: mov rax, r10
    rax = v6770;

    // 0x140b624ae: shr rax, 0x20
    rax = t158;

    // 0x140b624b2: shr rax, cl
    rax = t159;

    // 0x140b624b5: imul rdi, rdx
    rdi = t160;

    // 0x140b624b9: xor rax, r10
    rax = t161;

    // 0x140b624bc: imul rax, r8
    rax = t162;

    // 0x140b624c0: xor rax, rdi
    rax = t163;

    // 0x140b624cd: xor rdi, rax
    rdi = t164;

    // 0x140b624da: imul rcx, rdi
    rcx = t165;

    // 0x140b624e8: imul rdx, rdi
    rdx = t166;

    // 0x140b624ec: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4494;

    // 0x140b624f3: or rdi, qword ptr [rbp - 0xc8]
    rdi = t167;

    // 0x140b624fa: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4581;

    // 0x140b62501: or r8, rdi
    r8 = t168;

    // 0x140b62504: mov r10, qword ptr [rbp - 0x98]
    r10 = v4694;

    // 0x140b6250b: or r10, r8
    r10 = t169;

    // 0x140b62518: add r9, rdi
    r9 = t170;

    // 0x140b6251b: add r13, rdi
    r13 = t171;

    // 0x140b6251e: add r9, rdx
    r9 = t172;

    // 0x140b62521: or r10, r12
    r10 = v6862;

    // 0x140b62524: imul r10, r9
    r10 = t173;

    // 0x140b62528: sub rdx, r10
    rdx = t174;

    // 0x140b6252b: add r13, rdx
    r13 = t175;

    // 0x140b62532: sub r9, r13
    r9 = v6887;

    // 0x140b62535: sub r9, r10
    r9 = t176;

    // 0x140b62538: add r10, rcx
    r10 = t177;

    // 0x140b6253b: add r10, r13
    r10 = v6942;

    // 0x140b62548: add rcx, r10
    rcx = t178;

    // 0x140b6254f: add rcx, r9
    rcx = v6960;

    // 0x140b62559: mov r13, qword ptr [rbp - 0x18]
    r13 = v6004;

    // 0x140b6255d: mov rcx, r13
    rcx = v6991;

    // 0x140b62560: mov r8, qword ptr [rbp - 0x80]
    r8 = v3128;

    // 0x140b62576: add rdx, r8
    rdx = v6995;

    // 0x140b62595: add rdi, r8
    rdi = v7023;

    // 0x140b6259c: add rdx, rdi
    rdx = v7035;

    // 0x140b6259f: sub r8, rdi
    r8 = v7023;

    // 0x140b625a2: mov r9, qword ptr [rbp - 0x20]
    r9 = v6669;

    // 0x140b625aa: add r8, rdx
    r8 = v7039;

    // 0x140b625be: mov r8, r11
    r8 = v6712;

    // 0x140b625c1: imul rdx, r11
    rdx = t179;

    // 0x140b625cf: add rcx, rdx
    rcx = t180;

    // 0x140b625dc: xor rdx, rax
    rdx = t181;

    // 0x140b625e9: mov rdi, r11
    rdi = v6712;

    // 0x140b625ec: imul rdi, rax
    rdi = t182;

    // 0x140b625f3: imul rax, rdx
    rax = t183;

    // 0x140b625f7: add rax, rdi
    rax = t184;

    // 0x140b625fa: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4439;

    // 0x140b62605: sub rax, rcx
    rax = v7126;

    // 0x140b62612: add rdx, rax
    rdx = t185;

    // 0x140b62615: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4753;

    // 0x140b62620: add rdx, rcx
    rdx = v7136;

    // 0x140b62623: add r8, rdx
    r8 = v7082;

    // 0x140b62626: mov rax, r12
    rax = v6643;

    // 0x140b62629: or rax, rbx
    rax = v6667;

    // 0x140b6262c: or rax, r14
    rax = v6309;

    // 0x140b62636: add rdx, r8
    rdx = v7172;

    // 0x140b6264a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3154;

    // 0x140b62651: imul rax, rcx
    rax = t186;

    // 0x140b62659: add rax, rcx
    rax = v7229;

    // 0x140b6266d: imul rdi, rsi
    rdi = t187;

    // 0x140b6267b: mov rax, rsi
    rax = v6482;

    // 0x140b6267e: mul rcx
    rax = t188;
    rdx = t189;

    // 0x140b62681: mov rcx, rax
    rcx = v7268;

    // 0x140b62684: add rdx, rdi
    rdx = t190;

    // 0x140b62691: add rcx, rax
    rcx = t191;

    // 0x140b6269e: adc rdi, rdx
    rdi = t192;

    // 0x140b626a1: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3180;

    // 0x140b626ac: mov rax, rcx
    rax = v7285;

    // 0x140b626b2: mov r8, qword ptr [rbp - 0x150]
    r8 = v3167;

    // 0x140b626bd: add rdx, r8
    rdx = v7318;

    // 0x140b626c0: add rdx, rdi
    rdx = v7305;

    // 0x140b626db: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3193;

    // 0x140b626e2: imul rax, rcx
    rax = t193;

    // 0x140b626e6: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3234;

    // 0x140b626ed: sub rcx, rdx
    rcx = v7362;

    // 0x140b626f4: sub rax, rdx
    rax = v7364;

    // 0x140b626f7: sub rax, rcx
    rax = v7382;

    // 0x140b626fe: add rax, rcx
    rax = v7378;

    // 0x140b62701: add rdx, rax
    rdx = v7402;

    // 0x140b6270b: add rax, rdx
    rax = v7410;

    // 0x140b6271f: imul rcx, rsi
    rcx = t194;

    // 0x140b6272d: mov rax, rsi
    rax = v6482;

    // 0x140b62730: mul rdx
    rax = t195;
    rdx = t196;

    // 0x140b62733: add rdx, rcx
    rdx = t197;

    // 0x140b62740: add rax, rcx
    rax = t198;

    // 0x140b6274d: adc rcx, rdx
    rcx = t199;

    // 0x140b62750: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3219;

    // 0x140b6275b: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3206;

    // 0x140b62769: add rdx, rsi
    rdx = v7500;

    // 0x140b6276c: add rdx, rcx
    rdx = v7494;

    // 0x140b62787: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4190;

    // 0x140b6278e: sub rax, rcx
    rax = t200;

    // 0x140b62791: mov r8, r10
    r8 = v7134;

    // 0x140b62798: add rax, rcx
    rax = v7549;

    // 0x140b6279b: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4782;

    // 0x140b627a2: sub rdx, rax
    rdx = t201;

    // 0x140b627af: add rcx, rdx
    rcx = t202;

    // 0x140b627c0: sub rdx, rax
    rdx = t203;

    // 0x140b627c3: sub rdx, rcx
    rdx = v7599;

    // 0x140b627cb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5268;

    // 0x140b627cf: sub rsi, rax
    rsi = t204;

    // 0x140b627d2: sub rsi, rcx
    rsi = v7621;

    // 0x140b627d5: sub rsi, rdx
    rsi = v7629;

    // 0x140b627d8: mov rdi, rsi
    rdi = v7637;

    // 0x140b627e5: add rsi, rdi
    rsi = t205;

    // 0x140b627ed: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5783;

    // 0x140b627f1: sub rdi, rax
    rdi = t206;

    // 0x140b627f4: sub rdi, rcx
    rdi = v7663;

    // 0x140b627f7: sub rdi, rdx
    rdi = v7671;

    // 0x140b627fa: sub rdi, rsi
    rdi = v7679;

    // 0x140b627fd: mov r10, rdi
    r10 = v7687;

    // 0x140b6280a: add rdi, r10
    rdi = t207;

    // 0x140b6280d: add rax, qword ptr [rbp - 0xe0]
    rax = t208;

    // 0x140b62814: add rax, rcx
    rax = v7707;

    // 0x140b62817: add rax, rdx
    rax = v7715;

    // 0x140b6281a: add rax, rsi
    rax = v7723;

    // 0x140b62827: add rcx, rax
    rcx = t209;

    // 0x140b6282e: add rcx, rdi
    rcx = v7741;

    // 0x140b62842: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4307;

    // 0x140b62849: imul rax, rcx
    rax = t210;

    // 0x140b62857: imul rdx, rcx
    rdx = t211;

    // 0x140b62865: add rcx, rdx
    rcx = t212;

    // 0x140b6286c: or r12, r11
    r12 = v7158;

    // 0x140b6286f: sub rdx, rcx
    rdx = v7782;

    // 0x140b6287c: add rsi, rdx
    rsi = t213;

    // 0x140b62883: sub rdx, rsi
    rdx = v7807;

    // 0x140b62890: add rdi, rdx
    rdi = t214;

    // 0x140b62897: sub rdx, rdi
    rdx = v7829;

    // 0x140b628a4: add r8, rdx
    r8 = t215;

    // 0x140b628ab: add rax, qword ptr [rbp - 0xd8]
    rax = t216;

    // 0x140b628b2: add rax, rcx
    rax = v7873;

    // 0x140b628b5: add rax, rsi
    rax = v7881;

    // 0x140b628b8: add rax, rdi
    rax = v7889;

    // 0x140b628bb: add rax, r8
    rax = v7897;

    // 0x140b628c8: add rcx, rax
    rcx = t217;

    // 0x140b628cb: add rcx, qword ptr [rbp - 0x30]
    rcx = t218;

    // 0x140b628cf: mov r12, r15
    r12 = v6323;

    // 0x140b628d9: pop rbp
    rbp = v2057;

    // 0x1404547d2: mov rsp, r12
    rsp = v7931;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6315;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6691;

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
    rsi = v6972;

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
    rax = v7061;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7208;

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
    rbx = v7239;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7430;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v7965;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v8015;

    // 0x14001ac30: mov rdi, rcx
    rdi = v7959;

    // 0x14001ac41: mov r15, rdx
    r15 = v8232;

    // 0x14001ac48: mov rcx, rdx
    rcx = v8232;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = v8254;

    // 0x14001ac63: xor r15, rbx
    r15 = v8270;

    // 0x14001ac7e: xor r8, rax
    r8 = v8287;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v8303;

    // 0x14027c200: mov rax, rcx
    rax = v8305;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = 0xb1b83668ae027f08;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t219;
    *(uint8_t*)0x7fff001fee4e = t220;
    *(uint8_t*)0x7fff001fee4d = t221;
    *(uint8_t*)0x7fff001fee4c = t222;
    *(uint8_t*)0x7fff001fee4b = t223;
    *(uint8_t*)0x7fff001fee4a = t224;
    *(uint8_t*)0x7fff001fee49 = t225;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t226;
    *(uint8_t*)0x7fff001fee76 = t227;
    *(uint8_t*)0x7fff001fee75 = t228;
    *(uint8_t*)0x7fff001fee74 = t229;
    *(uint8_t*)0x7fff001fee73 = t230;
    *(uint8_t*)0x7fff001fee72 = t231;
    *(uint8_t*)0x7fff001fee71 = t232;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t233;
    *(uint8_t*)0x7fff001fee96 = t234;
    *(uint8_t*)0x7fff001fee95 = t235;
    *(uint8_t*)0x7fff001fee94 = t236;
    *(uint8_t*)0x7fff001fee93 = t237;
    *(uint8_t*)0x7fff001fee92 = t238;
    *(uint8_t*)0x7fff001fee91 = t239;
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
    *(uint8_t*)0x7fff001feecf = t240;
    *(uint8_t*)0x7fff001feece = t241;
    *(uint8_t*)0x7fff001feecd = t242;
    *(uint8_t*)0x7fff001feecc = t243;
    *(uint8_t*)0x7fff001feecb = t244;
    *(uint8_t*)0x7fff001feeca = t245;
    *(uint8_t*)0x7fff001feec9 = t246;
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
    *(uint8_t*)0x7fff001fee27 = t247;
    *(uint8_t*)0x7fff001fee26 = t248;
    *(uint8_t*)0x7fff001fee25 = t249;
    *(uint8_t*)0x7fff001fee24 = t250;
    *(uint8_t*)0x7fff001fee23 = t251;
    *(uint8_t*)0x7fff001fee22 = t252;
    *(uint8_t*)0x7fff001fee21 = t253;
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
    *(uint8_t*)0x7fff001fef2f = t254;
    *(uint8_t*)0x7fff001fef2e = t255;
    *(uint8_t*)0x7fff001fef2d = t256;
    *(uint8_t*)0x7fff001fef2c = t257;
    *(uint8_t*)0x7fff001fef2b = t258;
    *(uint8_t*)0x7fff001fef2a = t259;
    *(uint8_t*)0x7fff001fef29 = t260;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t261;
    *(uint8_t*)0x7fff001fef3e = t262;
    *(uint8_t*)0x7fff001fef3d = t263;
    *(uint8_t*)0x7fff001fef3c = t264;
    *(uint8_t*)0x7fff001fef3b = t265;
    *(uint8_t*)0x7fff001fef3a = t266;
    *(uint8_t*)0x7fff001fef39 = t267;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t268;
    *(uint8_t*)0x7fff001fef46 = t269;
    *(uint8_t*)0x7fff001fef45 = t270;
    *(uint8_t*)0x7fff001fef44 = t271;
    *(uint8_t*)0x7fff001fef43 = t272;
    *(uint8_t*)0x7fff001fef42 = t273;
    *(uint8_t*)0x7fff001fef41 = t274;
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
    *(uint8_t*)0x7fff001fef67 = t275;
    *(uint8_t*)0x7fff001fef66 = t276;
    *(uint8_t*)0x7fff001fef65 = t277;
    *(uint8_t*)0x7fff001fef64 = t278;
    *(uint8_t*)0x7fff001fef63 = t279;
    *(uint8_t*)0x7fff001fef62 = t280;
    *(uint8_t*)0x7fff001fef61 = t281;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t282;
    *(uint8_t*)0x7fff001fef96 = t283;
    *(uint8_t*)0x7fff001fef95 = t284;
    *(uint8_t*)0x7fff001fef94 = t285;
    *(uint8_t*)0x7fff001fef93 = t286;
    *(uint8_t*)0x7fff001fef92 = t287;
    *(uint8_t*)0x7fff001fef91 = t288;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t289;
    *(uint8_t*)0x7fff001fef9e = t290;
    *(uint8_t*)0x7fff001fef9d = t291;
    *(uint8_t*)0x7fff001fef9c = t292;
    *(uint8_t*)0x7fff001fef9b = t293;
    *(uint8_t*)0x7fff001fef9a = t294;
    *(uint8_t*)0x7fff001fef99 = t295;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t296;
    *(uint8_t*)0x7fff001fefb6 = t297;
    *(uint8_t*)0x7fff001fefb5 = t298;
    *(uint8_t*)0x7fff001fefb4 = t299;
    *(uint8_t*)0x7fff001fefb3 = t300;
    *(uint8_t*)0x7fff001fefb2 = t301;
    *(uint8_t*)0x7fff001fefb1 = t302;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140483773: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410d9a63: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410d9a74: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b61785: push rbp
    *(uint8_t*)0x7fff001fee37 = t275;
    *(uint8_t*)0x7fff001fee36 = t276;
    *(uint8_t*)0x7fff001fee35 = t277;
    *(uint8_t*)0x7fff001fee34 = t278;
    *(uint8_t*)0x7fff001fee33 = t279;
    *(uint8_t*)0x7fff001fee32 = t280;
    *(uint8_t*)0x7fff001fee31 = t281;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b61797: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x54;
    *(uint8_t*)0x7fff001fed56 = 0xf7;
    *(uint8_t*)0x7fff001fed55 = 0xf4;
    *(uint8_t*)0x7fff001fed54 = 0x60;
    *(uint8_t*)0x7fff001fed53 = 0xb0;
    *(uint8_t*)0x7fff001fed52 = 0x25;
    *(uint8_t*)0x7fff001fed51 = 0xab;
    *(uint64_t*)0x7fff001fed50 = v2794;

    // 0x140b617a3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t303;
    *(uint8_t*)0x7fff001fedd6 = t304;
    *(uint8_t*)0x7fff001fedd5 = t305;
    *(uint8_t*)0x7fff001fedd4 = t306;
    *(uint8_t*)0x7fff001fedd3 = t307;
    *(uint8_t*)0x7fff001fedd2 = t308;
    *(uint8_t*)0x7fff001fedd1 = t309;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x140b617d0: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfd470a6e312cf5e5;

    // 0x140b617d6: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2850;

    // 0x140b617e9: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfd470a6e312cf5e6;

    // 0x140b617f2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2880;

    // 0x140b61827: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x65e9d41adb687cf0;

    // 0x140b61831: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2948;

    // 0x140b61859: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2998;

    // 0x140b61866: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2905;

    // 0x140b61871: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3040;

    // 0x140b6187f: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x140b6188a: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t310;
    *(uint8_t*)0x7fff001fecfe = t311;
    *(uint8_t*)0x7fff001fecfd = t312;
    *(uint8_t*)0x7fff001fecfc = t313;
    *(uint8_t*)0x7fff001fecfb = t314;
    *(uint8_t*)0x7fff001fecfa = t315;
    *(uint8_t*)0x7fff001fecf9 = t316;
    *(uint64_t*)0x7fff001fecf8 = v3076;

    // 0x140b61895: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t317;
    *(uint8_t*)0x7fff001fed1e = t318;
    *(uint8_t*)0x7fff001fed1d = t319;
    *(uint8_t*)0x7fff001fed1c = t320;
    *(uint8_t*)0x7fff001fed1b = t321;
    *(uint8_t*)0x7fff001fed1a = t322;
    *(uint8_t*)0x7fff001fed19 = t323;
    *(uint64_t*)0x7fff001fed18 = v3089;

    // 0x140b618a3: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t324;
    *(uint8_t*)0x7fff001fed26 = t325;
    *(uint8_t*)0x7fff001fed25 = t326;
    *(uint8_t*)0x7fff001fed24 = t327;
    *(uint8_t*)0x7fff001fed23 = t328;
    *(uint8_t*)0x7fff001fed22 = t329;
    *(uint8_t*)0x7fff001fed21 = t330;
    *(uint64_t*)0x7fff001fed20 = v3102;

    // 0x140b618b1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3115;

    // 0x140b618bf: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3128;

    // 0x140b618ca: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t331;
    *(uint8_t*)0x7fff001feda6 = t332;
    *(uint8_t*)0x7fff001feda5 = t333;
    *(uint8_t*)0x7fff001feda4 = t334;
    *(uint8_t*)0x7fff001feda3 = t335;
    *(uint8_t*)0x7fff001feda2 = t336;
    *(uint8_t*)0x7fff001feda1 = t337;
    *(uint64_t*)0x7fff001feda0 = v3141;

    // 0x140b618d8: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t338;
    *(uint8_t*)0x7fff001fed7e = t339;
    *(uint8_t*)0x7fff001fed7d = t340;
    *(uint8_t*)0x7fff001fed7c = t341;
    *(uint8_t*)0x7fff001fed7b = t342;
    *(uint8_t*)0x7fff001fed7a = t343;
    *(uint8_t*)0x7fff001fed79 = t344;
    *(uint64_t*)0x7fff001fed78 = v3154;

    // 0x140b618e6: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3167;

    // 0x140b618f4: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3180;

    // 0x140b61902: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t345;
    *(uint8_t*)0x7fff001fecde = t346;
    *(uint8_t*)0x7fff001fecdd = t347;
    *(uint8_t*)0x7fff001fecdc = t348;
    *(uint8_t*)0x7fff001fecdb = t349;
    *(uint8_t*)0x7fff001fecda = t350;
    *(uint8_t*)0x7fff001fecd9 = t351;
    *(uint64_t*)0x7fff001fecd8 = v3193;

    // 0x140b61910: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3206;

    // 0x140b6191e: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3219;

    // 0x140b619e9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b619f0: mov dword ptr [rbp - 0x6c], esi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x140b61a00: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3234;

    // 0x140b61a2c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x3c;
    *(uint8_t*)0x7fff001fed36 = 0xcc;
    *(uint8_t*)0x7fff001fed35 = 0xb7;
    *(uint8_t*)0x7fff001fed34 = 0x98;
    *(uint8_t*)0x7fff001fed33 = 0xb8;
    *(uint8_t*)0x7fff001fed32 = 0xe9;
    *(uint8_t*)0x7fff001fed31 = 0xca;
    *(uint64_t*)0x7fff001fed30 = v3402;

    // 0x140b61a40: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b61a47: mov dword ptr [rbp - 0x70], r10d
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x1;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x140b61a7a: mov dword ptr [rbp - 0x30], r10d
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x140b61a8b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b61a96: mov dword ptr [rbp - 0x24], eax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x140b61acd: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3715;

    // 0x140b61b16: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x1;
    *(uint8_t*)0x7fff001fede9 = 0xab;
    *(uint64_t*)0x7fff001fede8 = v3792;

    // 0x140b61b33: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x745d92852381b0bc;

    // 0x140b61b39: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x140b61b46: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x745d92852381b0bb;

    // 0x140b61ba1: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xf2;
    *(uint8_t*)0x7fff001fedf6 = 0x7d;
    *(uint8_t*)0x7fff001fedf5 = 0x63;
    *(uint8_t*)0x7fff001fedf4 = 0x4f;
    *(uint8_t*)0x7fff001fedf3 = 0x55;
    *(uint8_t*)0x7fff001fedf2 = 0x82;
    *(uint8_t*)0x7fff001fedf1 = 0xa2;
    *(uint64_t*)0x7fff001fedf0 = v3945;

    // 0x140b61c66: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x41f57468;

    // 0x140b61c6c: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t352;
    *(uint8_t*)0x7fff001fecf6 = t353;
    *(uint8_t*)0x7fff001fecf5 = t354;
    *(uint8_t*)0x7fff001fecf4 = t355;
    *(uint8_t*)0x7fff001fecf3 = t356;
    *(uint8_t*)0x7fff001fecf2 = t357;
    *(uint8_t*)0x7fff001fecf1 = t358;
    *(uint64_t*)0x7fff001fecf0 = v4190;

    // 0x140b61cc2: cmp rbx, rcx
    *(bytes<0>*)<sym> = t359;

    // 0x140b61ccd: and eax, esi
    *(bytes<0>*)<sym> = t360;

    // 0x140b61ccf: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t361;
    *(uint8_t*)0x7fff001fed76 = t362;
    *(uint8_t*)0x7fff001fed75 = t363;
    *(uint8_t*)0x7fff001fed74 = t364;
    *(uint8_t*)0x7fff001fed73 = t365;
    *(uint8_t*)0x7fff001fed72 = t366;
    *(uint8_t*)0x7fff001fed71 = t367;
    *(uint64_t*)0x7fff001fed70 = v4307;

    // 0x140b61d46: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4439;

    // 0x140b61d73: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4494;

    // 0x140b61dbb: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4581;

    // 0x140b61e0b: cmp r15, rcx
    *(bytes<0>*)<sym> = t368;

    // 0x140b61e12: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4694;

    // 0x140b61e4a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4753;

    // 0x140b61e5b: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t369;
    *(uint8_t*)0x7fff001fed16 = t370;
    *(uint8_t*)0x7fff001fed15 = t371;
    *(uint8_t*)0x7fff001fed14 = t372;
    *(uint8_t*)0x7fff001fed13 = t373;
    *(uint8_t*)0x7fff001fed12 = t374;
    *(uint8_t*)0x7fff001fed11 = t375;
    *(uint64_t*)0x7fff001fed10 = v4782;

    // 0x140b61f2a: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x49;
    *(uint8_t*)0x7fff001fedbe = 0x6e;
    *(uint8_t*)0x7fff001fedbd = 0xf1;
    *(uint8_t*)0x7fff001fedbc = 0xa5;
    *(uint8_t*)0x7fff001fedbb = 0x9f;
    *(uint8_t*)0x7fff001fedba = 0xee;
    *(uint8_t*)0x7fff001fedb9 = 0x89;
    *(uint64_t*)0x7fff001fedb8 = v4164;

    // 0x140b61f35: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5042;

    // 0x140b61f44: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5064;

    // 0x140b61fa3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9fc3045fd0e651f6;

    // 0x140b61fdb: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5237;

    // 0x140b61fe9: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x3c;
    *(uint8_t*)0x7fff001fedde = 0x8c;
    *(uint8_t*)0x7fff001feddd = 0xfc;
    *(uint8_t*)0x7fff001feddc = 0xa5;
    *(uint8_t*)0x7fff001feddb = 0x73;
    *(uint8_t*)0x7fff001fedda = 0x2a;
    *(uint8_t*)0x7fff001fedd9 = 0x72;
    *(uint64_t*)0x7fff001fedd8 = v5268;

    // 0x140b61ff3: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5096;

    // 0x140b62087: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5462;

    // 0x140b6209f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa3a5900b1536a150;

    // 0x140b620e4: mov qword ptr [rcx + r9], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v5548;

    // 0x140b620fc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x42989e150acc92d3;

    // 0x140b6213d: mov dword ptr [rcx + r15], esi
    *(uint8_t*)0x7fff001fecbb = 0x41;
    *(uint8_t*)0x7fff001fecba = 0xf5;
    *(uint8_t*)0x7fff001fecb9 = 0x74;
    *(uint8_t*)0x7fff001fecb8 = 0x68;
    *(uint32_t*)0x7fff001fecb8 = 0x41f57468;

    // 0x140b6215b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9eb604d12c3d7794;

    // 0x140b6219e: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5754;

    // 0x140b621b0: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x48;
    *(uint8_t*)0x7fff001fede6 = 0x5;
    *(uint8_t*)0x7fff001fede5 = 0xc2;
    *(uint8_t*)0x7fff001fede4 = 0xbd;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x1a;
    *(uint8_t*)0x7fff001fede1 = 0x9;
    *(uint64_t*)0x7fff001fede0 = v5783;

    // 0x140b621f2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t376;
    *(uint8_t*)0x7fff001fee06 = t377;
    *(uint8_t*)0x7fff001fee05 = t378;
    *(uint8_t*)0x7fff001fee04 = t379;
    *(uint8_t*)0x7fff001fee03 = t380;
    *(uint8_t*)0x7fff001fee02 = t381;
    *(uint8_t*)0x7fff001fee01 = t382;
    *(uint64_t*)0x7fff001fee00 = v5875;

    // 0x140b6225b: and r9d, eax
    *(bytes<0>*)<sym> = t383;

    // 0x140b62274: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6004;

    // 0x140b622ac: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6064;

    // 0x140b622db: cmp rbx, r10
    *(bytes<0>*)<sym> = t384;

    // 0x140b622de: adc r13d, eax
    *(bytes<0>*)<sym> = t385;

    // 0x140b622e4: cmp rbx, r11
    *(bytes<0>*)<sym> = t386;

    // 0x140b622e7: sbb r13d, r9d
    *(bytes<0>*)<sym> = t387;

    // 0x140b62340: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t388;
    *(uint8_t*)0x7fff001fee46 = t389;
    *(uint8_t*)0x7fff001fee45 = t390;
    *(uint8_t*)0x7fff001fee44 = t391;
    *(uint8_t*)0x7fff001fee43 = t392;
    *(uint8_t*)0x7fff001fee42 = t393;
    *(uint8_t*)0x7fff001fee41 = t394;
    *(uint64_t*)0x7fff001fee40 = v6325;

    // 0x140b62343: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t395;
    *(uint8_t*)0x7fff001fee4e = t396;
    *(uint8_t*)0x7fff001fee4d = t397;
    *(uint8_t*)0x7fff001fee4c = t398;
    *(uint8_t*)0x7fff001fee4b = t399;
    *(uint8_t*)0x7fff001fee4a = t400;
    *(uint8_t*)0x7fff001fee49 = t401;
    *(uint64_t*)0x7fff001fee48 = v6315;

    // 0x140b623a1: movzx esi, bl
    *(bytes<0>*)<sym> = t402;
    *(bytes<0>*)<sym> = t403;

    // 0x140b62404: mov qword ptr [r15 + 0x18], rdx
    *(uint64_t*)0x7fff001fee58 = v6557;

    // 0x140b62408: mov qword ptr [r15 + 0x10], rax
    *(uint64_t*)0x7fff001fee50 = v6544;

    // 0x140b62452: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6669;

    // 0x140b6245d: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t404;
    *(uint8_t*)0x7fff001fee76 = t405;
    *(uint8_t*)0x7fff001fee75 = t406;
    *(uint8_t*)0x7fff001fee74 = t407;
    *(uint8_t*)0x7fff001fee73 = t408;
    *(uint8_t*)0x7fff001fee72 = t409;
    *(uint8_t*)0x7fff001fee71 = t410;
    *(uint64_t*)0x7fff001fee70 = v6691;

    // 0x140b62552: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t411;
    *(uint8_t*)0x7fff001feece = t412;
    *(uint8_t*)0x7fff001feecd = t413;
    *(uint8_t*)0x7fff001feecc = t414;
    *(uint8_t*)0x7fff001feecb = t415;
    *(uint8_t*)0x7fff001feeca = t416;
    *(uint8_t*)0x7fff001feec9 = t417;
    *(uint64_t*)0x7fff001feec8 = v6972;

    // 0x140b625ad: mov qword ptr [r15 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7061;

    // 0x140b62639: mov qword ptr [r15 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t418;
    *(uint8_t*)0x7fff001fef3e = t419;
    *(uint8_t*)0x7fff001fef3d = t420;
    *(uint8_t*)0x7fff001fef3c = t421;
    *(uint8_t*)0x7fff001fef3b = t422;
    *(uint8_t*)0x7fff001fef3a = t423;
    *(uint8_t*)0x7fff001fef39 = t424;
    *(uint64_t*)0x7fff001fef38 = v7208;

    // 0x140b6265c: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t425;
    *(uint8_t*)0x7fff001fef96 = t426;
    *(uint8_t*)0x7fff001fef95 = t427;
    *(uint8_t*)0x7fff001fef94 = t428;
    *(uint8_t*)0x7fff001fef93 = t429;
    *(uint8_t*)0x7fff001fef92 = t430;
    *(uint8_t*)0x7fff001fef91 = t431;
    *(uint64_t*)0x7fff001fef90 = v7239;

    // 0x140b626c3: mov qword ptr [r15 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7330;

    // 0x140b626ca: mov qword ptr [r15 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v7311;

    // 0x140b6270e: mov qword ptr [r15 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7430;

    // 0x140b6276f: mov qword ptr [r15 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v7517;

    // 0x140b62776: mov qword ptr [r15 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v7504;

    // 0x140b62831: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t432;
    *(uint8_t*)0x7fff001fefde = t433;
    *(uint8_t*)0x7fff001fefdd = t434;
    *(uint8_t*)0x7fff001fefdc = t435;
    *(uint8_t*)0x7fff001fefdb = t436;
    *(uint8_t*)0x7fff001fefda = t437;
    *(uint8_t*)0x7fff001fefd9 = t438;
    *(uint64_t*)0x7fff001fefd8 = v7753;

    // 0x1404547d5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x1404547da;

    // 0x1404547e2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x1404547e6;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t439;
    *(uint8_t*)0x7fff001feff6 = t440;
    *(uint8_t*)0x7fff001feff5 = t441;
    *(uint8_t*)0x7fff001feff4 = t442;
    *(uint8_t*)0x7fff001feff3 = t443;
    *(uint8_t*)0x7fff001feff2 = t444;
    *(uint8_t*)0x7fff001feff1 = t445;
    *(uint64_t*)0x7fff001feff0 = v7995;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t446;
    *(uint8_t*)0x7fff001fefee = t447;
    *(uint8_t*)0x7fff001fefed = t448;
    *(uint8_t*)0x7fff001fefec = t449;
    *(uint8_t*)0x7fff001fefeb = t450;
    *(uint8_t*)0x7fff001fefea = t451;
    *(uint8_t*)0x7fff001fefe9 = t452;
    *(uint64_t*)0x7fff001fefe8 = v7971;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t453;
    *(uint8_t*)0x7fff001fefe6 = t454;
    *(uint8_t*)0x7fff001fefe5 = t455;
    *(uint8_t*)0x7fff001fefe4 = t456;
    *(uint8_t*)0x7fff001fefe3 = t457;
    *(uint8_t*)0x7fff001fefe2 = t458;
    *(uint8_t*)0x7fff001fefe1 = t459;
    *(uint64_t*)0x7fff001fefe0 = v7993;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7969;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t460;
    *(uint8_t*)0x7fff001fefd6 = t461;
    *(uint8_t*)0x7fff001fefd5 = t462;
    *(uint8_t*)0x7fff001fefd4 = t463;
    *(uint8_t*)0x7fff001fefd3 = t464;
    *(uint8_t*)0x7fff001fefd2 = t465;
    *(uint8_t*)0x7fff001fefd1 = t466;
    *(uint64_t*)0x7fff001fefd0 = v7979;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t467;
    *(uint8_t*)0x7fff001fefce = t468;
    *(uint8_t*)0x7fff001fefcd = t469;
    *(uint8_t*)0x7fff001fefcc = t470;
    *(uint8_t*)0x7fff001fefcb = t471;
    *(uint8_t*)0x7fff001fefca = t472;
    *(uint8_t*)0x7fff001fefc9 = t473;
    *(uint64_t*)0x7fff001fefc8 = v8011;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t474;
    *(uint8_t*)0x7fff001fefc6 = t475;
    *(uint8_t*)0x7fff001fefc5 = t476;
    *(uint8_t*)0x7fff001fefc4 = t477;
    *(uint8_t*)0x7fff001fefc3 = t478;
    *(uint8_t*)0x7fff001fefc2 = t479;
    *(uint8_t*)0x7fff001fefc1 = t480;
    *(uint64_t*)0x7fff001fefc0 = v8009;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0xb1b83668ae027f5b;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0xb1b83668ae027c7b;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t481;
    *(uint8_t*)0x7fff001fee96 = t482;
    *(uint8_t*)0x7fff001fee95 = t483;
    *(uint8_t*)0x7fff001fee94 = t484;
    *(uint8_t*)0x7fff001fee93 = t485;
    *(uint8_t*)0x7fff001fee92 = t486;
    *(uint8_t*)0x7fff001fee91 = t487;
    *(uint64_t*)0x7fff001fee90 = v8228;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v8330;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = 0xb1;
    *(uint8_t*)0x7fff001fee7e = 0xb8;
    *(uint8_t*)0x7fff001fee7d = 0x36;
    *(uint8_t*)0x7fff001fee7c = 0x68;
    *(uint8_t*)0x7fff001fee7b = 0xae;
    *(uint8_t*)0x7fff001fee7a = 0x2;
    *(uint8_t*)0x7fff001fee79 = 0x7f;
    *(uint64_t*)0x7fff001fee78 = v8289;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8332;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v8305;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v8326;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8226;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
