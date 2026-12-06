# Devirtualized pseudocode — chain driver_1404379fe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404379fe` |
| seed | `0xbd1d9334cd25d213` |
| insns_emulated | `1270` |
| expected_insns | `1126` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1120 |
| raw mem_writes | 1654 |
| stmts after lifting | 2774 |
| constant-only writes before fold | 1314 |
| constant-only writes after fold  | 1314 |
| byte-stores coalesced | 164 |
| stmts killed by DCE | 754 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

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
    t1 = (v3815 - v3781)
    t2 = (v3817 - v3811)
    t3 = (v3833 + v3811)
    t4 = (v3837 + v2795)
    t5 = (v3864 + 0xffffffffffffff70)
    t6 = -(v3837)
    t7 = zext<?>(v3897)
    t8 = zext<?>(v3906)
    t9 = zext<?>(v3919)
   t10 = concat(v3760, v3761, v3762, v3763, v3929, v3930, v3931, v3932)
   t11 = (v3623 - v4212)
   t12 = (v4227 + v4219)
   t13 = (v4239 + v4247)
   t14 = (v4855 ^ v4840)
   t15 = (v4857 * v4840)
   t16 = (v4868 >> 0x3c)
   t17 = (v4877 >> 0x20)
   t18 = (v4879 >> (zext<64>(extract<7:0>(v4870)) & 0x3f))
   t19 = (v4886 ^ v4864)
   t20 = (v4907 * v4840)
   t21 = (v4920 ^ v4918)
   t22 = (v4924 * v4918)
   t23 = (v4935 >> 0x3c)
   t24 = (v4944 >> 0x20)
   t25 = (v4946 >> (zext<64>(extract<7:0>(v4937)) & 0x3f))
   t26 = (v4953 ^ v4931)
   t27 = (v4960 * v4918)
   t28 = (v4967 ^ v4914)
   t29 = (v4980 ^ v4978)
   t30 = (v4982 * v4978)
   t31 = (v4993 >> 0x3c)
   t32 = (v5002 >> 0x20)
   t33 = (v5004 >> (zext<64>(extract<7:0>(v4995)) & 0x3f))
   t34 = (v5018 + v4971)
   t35 = (v5011 ^ v4989)
   t36 = (v5028 * v4978)
   t37 = (v5035 ^ v4914)
   t38 = (v5048 ^ v5046)
   t39 = (v5050 * v5046)
   t40 = (v5061 >> 0x3c)
   t41 = (v5070 >> 0x20)
   t42 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
   t43 = (v5086 ^ v5039)
   t44 = (v5079 ^ v5057)
   t45 = (v5095 * v5046)
   t46 = (v5102 ^ v4914)
   t47 = (v5113 ^ v5106)
   t48 = (v5115 | v5088)
   t49 = concat(0x0, ((v5138 == 1) ? 0x1 : 0x0))
   t50 = (v5144 ^ v5142)
   t51 = (v5146 * v5142)
   t52 = (v5157 >> 0x3c)
   t53 = (v5166 >> 0x20)
   t54 = (v5168 >> (zext<64>(extract<7:0>(v5159)) & 0x3f))
   t55 = (v5175 ^ v5153)
   t56 = (v5182 * v5142)
   t57 = (v5189 ^ v4914)
   t58 = concat(0x0, ((v5215 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v5219)
   t60 = (v5220 * v5020)
   t61 = (v5235 ^ v5231)
   t62 = (v5237 * v5231)
   t63 = (v5248 >> 0x3c)
   t64 = (v5257 >> 0x20)
   t65 = (v5259 >> (zext<64>(extract<7:0>(v5250)) & 0x3f))
   t66 = (v5275 ^ v5273)
   t67 = (v5277 * v5273)
   t68 = (v5288 >> 0x3c)
   t69 = (v5297 >> 0x20)
   t70 = (v5299 >> (zext<64>(extract<7:0>(v5290)) & 0x3f))
   t71 = (v5266 ^ v5244)
   t72 = (v5313 * v5231)
   t73 = (v5306 ^ v5284)
   t74 = (v5324 * v5273)
   t75 = (v5331 ^ v5320)
   t76 = (v5342 ^ v5335)
   t77 = (v5353 ^ v5351)
   t78 = (v5355 * v5351)
   t79 = (v5366 >> 0x3c)
   t80 = (v5375 >> 0x20)
   t81 = (v5377 >> (zext<64>(extract<7:0>(v5368)) & 0x3f))
   t82 = (v5384 ^ v5362)
   t83 = (v5391 * v5351)
   t84 = (v5398 ^ v5320)
   t85 = (v5409 ^ v5402)
   t86 = (v5420 ^ v5418)
   t87 = (v5422 * v5418)
   t88 = (v5433 >> 0x3c)
   t89 = (v5442 >> 0x20)
   t90 = (v5444 >> (zext<64>(extract<7:0>(v5435)) & 0x3f))
   t91 = (v5411 | v5344)
   t92 = (v5451 ^ v5429)
   t93 = (v5465 * v5418)
   t94 = (v5472 ^ v5320)
   t95 = (v5483 ^ v5476)
   t96 = (v5503 - v5227)
   t97 = (v5485 | v5458)
   t98 = concat(0x0, ((v5542 == 1) ? 0x1 : 0x0))
   t99 = (v5548 ^ v5546)
  t100 = (v5550 * v5546)
  t101 = (v5561 >> 0x3c)
  t102 = (v5570 >> 0x20)
  t103 = (v5572 >> (zext<64>(extract<7:0>(v5563)) & 0x3f))
  t104 = zext<?>(v5599)
  t105 = (v5579 ^ v5557)
  t106 = (v5618 * v5546)
  t107 = (v5625 ^ v5320)
  t108 = (v5526 + v5227)
  t109 = (v5655 - v5647)
  t110 = (v5665 + v5657)
  t111 = (v5667 * v5600)
  t112 = (v5675 + v5647)
  t113 = (v5691 ^ v5687)
  t114 = (v5693 * v5687)
  t115 = (v5704 >> 0x3c)
  t116 = (v5713 >> 0x20)
  t117 = (v5715 >> (zext<64>(extract<7:0>(v5706)) & 0x3f))
  t118 = (v5731 ^ v5729)
  t119 = (v5735 * v5729)
  t120 = (v5746 >> 0x3c)
  t121 = (v5755 >> 0x20)
  t122 = (v5757 >> (zext<64>(extract<7:0>(v5748)) & 0x3f))
  t123 = (v5722 ^ v5700)
  t124 = (v5771 * v5687)
  t125 = (v5764 ^ v5742)
  t126 = (v5782 * v5729)
  t127 = (v5778 ^ v5789)
  t128 = (v5800 ^ v5793)
  t129 = (v5811 ^ v5809)
  t130 = (v5813 * v5809)
  t131 = (v5824 >> 0x3c)
  t132 = (v5833 >> 0x20)
  t133 = (v5835 >> (zext<64>(extract<7:0>(v5826)) & 0x3f))
  t134 = (v5842 ^ v5820)
  t135 = (v5849 * v5809)
  t136 = (v5856 ^ v5789)
  t137 = (v5867 ^ v5860)
  t138 = (v5878 ^ v5876)
  t139 = (v5880 * v5876)
  t140 = (v5891 >> 0x3c)
  t141 = (v5900 >> 0x20)
  t142 = (v5902 >> (zext<64>(extract<7:0>(v5893)) & 0x3f))
  t143 = (v5869 | v5802)
  t144 = (v5909 ^ v5887)
  t145 = (v5923 * v5876)
  t146 = (v5930 ^ v5789)
  t147 = (v5941 ^ v5934)
  t148 = (v5961 - v5679)
  t149 = (v5943 | v5916)
  t150 = concat(0x0, ((v5993 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v5999)
  t152 = (v5733 ^ v6007)
  t153 = (v6009 * v6007)
  t154 = (v6020 >> 0x3c)
  t155 = (v6029 >> 0x20)
  t156 = (v6031 >> (zext<64>(extract<7:0>(v6022)) & 0x3f))
  t157 = (v6038 ^ v6016)
  t158 = (v6045 * v6007)
  t159 = (v6052 ^ v5789)
  t160 = (v6074 - v5679)
  t161 = (v6076 - v5984)
  t162 = (v6092 + v6084)
  t163 = (v6106 ^ v6102)
  t164 = (v6108 * v6102)
  t165 = (v6119 >> 0x3c)
  t166 = (v6128 >> 0x20)
  t167 = (v6130 >> (zext<64>(extract<7:0>(v6121)) & 0x3f))
  t168 = (v6146 ^ v6144)
  t169 = (v6148 * v6144)
  t170 = (v6159 >> 0x3c)
  t171 = (v6168 >> 0x20)
  t172 = (v6170 >> (zext<64>(extract<7:0>(v6161)) & 0x3f))
  t173 = (v6137 ^ v6115)
  t174 = (v6184 * v6102)
  t175 = (v6177 ^ v6155)
  t176 = (v6195 * v6144)
  t177 = (v6202 ^ v6191)
  t178 = (v6213 ^ v6206)
  t179 = (v6224 ^ v6222)
  t180 = (v6226 * v6222)
  t181 = (v6237 >> 0x3c)
  t182 = (v6246 >> 0x20)
  t183 = (v6248 >> (zext<64>(extract<7:0>(v6239)) & 0x3f))
  t184 = (v6255 ^ v6233)
  t185 = (v6262 * v6222)
  t186 = (v6269 ^ v6191)
  t187 = (v6280 ^ v6273)
  t188 = (v6291 ^ v6289)
  t189 = (v6293 * v6289)
  t190 = (v6304 >> 0x3c)
  t191 = (v6313 >> 0x20)
  t192 = (v6315 >> (zext<64>(extract<7:0>(v6306)) & 0x3f))
  t193 = (v6282 | v6215)
  t194 = (v6322 ^ v6300)
  t195 = (v6336 * v6289)
  t196 = (v6343 ^ v6191)
  t197 = (v6354 ^ v6347)
  t198 = (v6094 * v6000)
  t199 = (v5984 + v6374)
  t200 = (v6389 + v5679)
  t201 = (v6399 - v6391)
  t202 = (v6356 | v6329)
  t203 = concat(0x0, ((v6431 == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v6437)
  t205 = (v6447 ^ v6445)
  t206 = (v6449 * v6445)
  t207 = (v6460 >> 0x3c)
  t208 = (v6469 >> 0x20)
  t209 = (v6471 >> (zext<64>(extract<7:0>(v6462)) & 0x3f))
  t210 = (v6478 ^ v6456)
  t211 = (v6485 * v6445)
  t212 = (v6492 ^ v6191)
  t213 = (v6496 - v5679)
  t214 = (v6503 - v5984)
  t215 = (v6511 - v6374)
  t216 = (v6519 - v6422)
  t217 = (v6535 + v6527)
  t218 = (v6391 + v2805)
  t219 = (v6545 + v6422)
  t220 = (v6561 + v6553)
  t221 = (v6537 * v6438)
  t222 = (v6563 + v6573)
  t223 = (0x4 + v6596)
  t224 = (v6600 & v6598)
  t225 = (v6596 >> 0x23)
  t226 = zext<?>(v6624)
  t227 = (v6625 << 0x23)
  t228 = (v6633 | v6602)
  t229 = (v6651 - v6640)
  t230 = (v6710 * v6692)
  t231 = (v6712 + v6640)
  t232 = (v6104 - v6716)
  t233 = (v6653 - v6712)
  t234 = (v6741 - v6737)
  t235 = (v6784 - v6640)
  t236 = (v6786 - v6712)
  t237 = (v6716 + v6737)
  t238 = (v6794 - v6737)
  t239 = (v6820 * v6822)
  t240 = (v6802 + v6824)
  t241 = (v6810 - v6824)
  t242 = (v6818 - v6824)
  t243 = (v6828 + v6854)
  t244 = (v6852 - v6854)
  t245 = (v6866 * v6571)
  t246 = (v6874 + v6858)
  t247 = (v7011 + v7019)
  t248 = (v7023 * v7021)
  t249 = (v6910 ^ v3094)
  t250 = (v7044 >> 0x14)
  t251 = (v7051 + v7011)
  t252 = (v7058 - v7025)
  t253 = (v7011 + v3146)
  t254 = (v7080 - v7025)
  t255 = (v7025 + v7076)
  t256 = (v7088 - v7076)
  t257 = (v7021 - v7096)
  t258 = (v6920 + v7096)
  t259 = (v7122 * v6822)
  t260 = (v7098 - v7126)
  t261 = (v7106 - v7126)
  t262 = (v7114 + v7126)
  t263 = (v7138 - v7156)
  t264 = (v7146 + v7156)
  t265 = (v7176 + v7168)
  t266 = (v7160 * v6571)
  t267 = (v7178 + v7186)
  t268 = (v7209 - v7211)
  t269 = (v7228 | v7154)
  t270 = (v7248 | v7250)
  t271 = (v7252 | v7221)
  t272 = (v7266 | v7250)
  t273 = (v7268 | v7241)
  t274 = (v7275 | v7124)
  t275 = (v7213 * v7284)
  t276 = (v7291 + v7211)
  t277 = (v7314 - v7019)
  t278 = (v7259 * v7316)
  t279 = (v6776 - v7019)
  t280 = (v7324 + v7019)
  t281 = (v7328 - v7324)
  t282 = (v7316 - v7324)
  t283 = (v7336 + v7354)
  t284 = (v7346 - v7354)
  t285 = (v7366 * v6878)
  t286 = (v7374 + v7358)
  t287 = (v7412 - v7414)
  t288 = (v7416 * v7284)
  t289 = (v7424 + v7414)
  t290 = (v7447 - v7396)
  t291 = (v7459 | v7282)
  t292 = (v7466 * v7449)
  t293 = (v7473 + v7396)
  t294 = (v7518 * v7508)
  t295 = (v7524 - v7520)
  t296 = (v7540 | v7124)
  t297 = (v7508 - v7520)
  t298 = (v7562 - v7536)
  t299 = (v7570 * v7555)
  t300 = (v7520 + v4548)
  t301 = (v7582 + v7536)
  t302 = (v7590 + v7578)
  t303 = (v7608 - v7610)
  t304 = (v7612 * v7284)
  t305 = (v7620 + v7610)
  t306 = (v7632 - v7634)
  t307 = (v7646 | v7250)
  t308 = (v7653 | v7542)
  t309 = (v7660 | v7124)
  t310 = (v7667 * v7636)
  t311 = (v7674 + v7634)
  t312 = (v7686 - v7688)
  t313 = (v7690 * v7284)
  t314 = (v7698 + v7688)
  t315 = zext<?>(v7741)
  t316 = (v7742 ^ v7733)
  t317 = (v7744 & v7723)
  t318 = (v7779 + v7760)
  t319 = (v7789 * v7781)
  t320 = (v7751 + v7760)
  t321 = (v7806 - v7791)
  t322 = (v7791 + v7822)
  t323 = (v7781 - v7826)
  t324 = (v7839 * v7124)
  t325 = zext<?>(v7877)
  t326 = zext<?>(v7880)
  t327 = zext<?>(v7888)
  t328 = zext<?>(v7891)
  t329 = zext<?>(v7899)
  t330 = zext<?>(v7908)
  t331 = zext<?>(v7911)
  t332 = zext<?>(v7919)
  t333 = zext<?>(v7928)
  t334 = zext<?>(v7931)
  t335 = zext<?>(v7940)
  t336 = (v7948 >> 0x1b)
  t337 = zext<?>(v7957)
  t338 = zext<?>(v7960)
  t339 = (v7968 >> 0x1a)
  t340 = zext<?>(v7977)
  t341 = concat(0x0, (((~(v7994) & ~(v7998)) == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v8010)
  t343 = zext<?>(v8021)
  t344 = zext<?>(v8030)
  t345 = (v8031 << 0x1b)
  t346 = (v7941 | v8041)
  t347 = zext<?>(v8055)
  t348 = zext<?>(v8063)
  t349 = (v8071 >> 0x36)
  t350 = (v7875 >> 0x35)
  t351 = zext<?>(v8087)
  t352 = zext<?>(v8102)
  t353 = concat(0x0, ((v8109 == 1) ? 0x1 : 0x0))
  t354 = zext<?>(v8113)
  t355 = concat(0x0, (((~(v8130) & ~(v8134)) == 1) ? 0x1 : 0x0))
  t356 = zext<?>(v8138)
  t357 = zext<?>(v8146)
  t358 = concat(extract<63:16>(v8073), (extract<15:0>(v8073) + zext<?>(v8156)))
  t359 = zext<?>(v8309)
  t360 = (v8318 & v8048)
  t361 = (v8320 + v7760)
  t362 = zext<?>(v8335)
  t363 = (v8336 << 0x36)
  t364 = (v8327 + v8344)
  t365 = (v8351 - v7791)
  t366 = (v8359 - v7822)
  t367 = (v8367 - v8375)
  t368 = (v8389 - v8375)
  t369 = (v8391 - v8385)
  t370 = (v8399 * v6571)
  t371 = (v8411 + v7826)
  t372 = (v8413 + v8375)
  t373 = (v8421 + v8385)
  t374 = (v8437 + v8429)
  t375 = (v8439 + v8407)
  t376 = (v8468 - v8466)
  t377 = (v8478 + v8470)
  t378 = (v8466 + v2805)
  t379 = (v8498 + v8496)
  t380 = (v8480 * v8508)
  t381 = (v8500 + v8510)
  t382 = (v8557 * v5600)
  t383 = (v8551 - v8565)
  t384 = (v8577 + v8569)
  t385 = (v8569 - v8587)
  t386 = (v8599 + v8591)
  t387 = (v8601 * v8508)
  t388 = (v8591 - v8609)
  t389 = (v8623 + v8621)
  t390 = (v8625 * v7282)
  t391 = (v8637 + v8565)
  t392 = (v8645 + v8587)
  t393 = (v8653 + v8609)
  t394 = (v8661 + v8633)
  t395 = (v8677 + v8669)
  t396 = (v8679 + v8164)
  t397 = (v8777 * v8992)
  t398 = (v8998 >> 0x20)
  t399 = (v9007 >> 0x3c)
  t400 = (v9000 >> (zext<64>(extract<7:0>(v9009)) & 0x3f))
  t401 = (v9016 ^ v8994)
  t402 = (v9025 * v8992)
  t403 = (v9032 ^ v8988)
  t404 = (v9043 * v9036)
  t405 = (v9049 ^ v9045)
  t406 = concat(extract<63:8>(v9051), 0x0)
  t407 = concat(extract<63:8>(v9051), 0x8)
  t408 = extract<63:56>(v2048)
  t409 = extract<55:48>(v2048)
  t410 = extract<47:40>(v2048)
  t411 = extract<39:32>(v2048)
  t412 = extract<31:24>(v2048)
  t413 = extract<23:16>(v2048)
  t414 = extract<15:8>(v2048)
  t415 = extract<63:56>(v2050)
  t416 = extract<55:48>(v2050)
  t417 = extract<47:40>(v2050)
  t418 = extract<39:32>(v2050)
  t419 = extract<31:24>(v2050)
  t420 = extract<23:16>(v2050)
  t421 = extract<15:8>(v2050)
  t422 = extract<63:56>(v2054)
  t423 = extract<55:48>(v2054)
  t424 = extract<47:40>(v2054)
  t425 = extract<39:32>(v2054)
  t426 = extract<31:24>(v2054)
  t427 = extract<23:16>(v2054)
  t428 = extract<15:8>(v2054)
  t429 = extract<63:56>(v2058)
  t430 = extract<55:48>(v2058)
  t431 = extract<47:40>(v2058)
  t432 = extract<39:32>(v2058)
  t433 = extract<31:24>(v2058)
  t434 = extract<23:16>(v2058)
  t435 = extract<15:8>(v2058)
  t436 = extract<63:56>(v2056)
  t437 = extract<55:48>(v2056)
  t438 = extract<47:40>(v2056)
  t439 = extract<39:32>(v2056)
  t440 = extract<31:24>(v2056)
  t441 = extract<23:16>(v2056)
  t442 = extract<15:8>(v2056)
  t443 = extract<63:56>(v2051)
  t444 = extract<55:48>(v2051)
  t445 = extract<47:40>(v2051)
  t446 = extract<39:32>(v2051)
  t447 = extract<31:24>(v2051)
  t448 = extract<23:16>(v2051)
  t449 = extract<15:8>(v2051)
  t450 = extract<63:56>(v2053)
  t451 = extract<55:48>(v2053)
  t452 = extract<47:40>(v2053)
  t453 = extract<39:32>(v2053)
  t454 = extract<31:24>(v2053)
  t455 = extract<23:16>(v2053)
  t456 = extract<15:8>(v2053)
  t457 = extract<63:56>(v2055)
  t458 = extract<55:48>(v2055)
  t459 = extract<47:40>(v2055)
  t460 = extract<39:32>(v2055)
  t461 = extract<31:24>(v2055)
  t462 = extract<23:16>(v2055)
  t463 = extract<15:8>(v2055)
  t464 = extract<63:56>(v2057)
  t465 = extract<55:48>(v2057)
  t466 = extract<47:40>(v2057)
  t467 = extract<39:32>(v2057)
  t468 = extract<31:24>(v2057)
  t469 = extract<23:16>(v2057)
  t470 = extract<15:8>(v2057)
  t471 = extract<63:56>(v2403)
  t472 = extract<55:48>(v2403)
  t473 = extract<47:40>(v2403)
  t474 = extract<39:32>(v2403)
  t475 = extract<31:24>(v2403)
  t476 = extract<23:16>(v2403)
  t477 = extract<15:8>(v2403)
  t478 = extract<63:56>(v2059)
  t479 = extract<55:48>(v2059)
  t480 = extract<47:40>(v2059)
  t481 = extract<39:32>(v2059)
  t482 = extract<31:24>(v2059)
  t483 = extract<23:16>(v2059)
  t484 = extract<15:8>(v2059)
  t485 = extract<63:56>(v2049)
  t486 = extract<55:48>(v2049)
  t487 = extract<47:40>(v2049)
  t488 = extract<39:32>(v2049)
  t489 = extract<31:24>(v2049)
  t490 = extract<23:16>(v2049)
  t491 = extract<15:8>(v2049)
  t492 = extract<63:56>(v2999)
  t493 = extract<55:48>(v2999)
  t494 = extract<47:40>(v2999)
  t495 = extract<39:32>(v2999)
  t496 = extract<31:24>(v2999)
  t497 = extract<23:16>(v2999)
  t498 = extract<15:8>(v2999)
  t499 = extract<63:56>(v3014)
  t500 = extract<55:48>(v3014)
  t501 = extract<47:40>(v3014)
  t502 = extract<39:32>(v3014)
  t503 = extract<31:24>(v3014)
  t504 = extract<23:16>(v3014)
  t505 = extract<15:8>(v3014)
  t506 = extract<63:56>(v3029)
  t507 = extract<55:48>(v3029)
  t508 = extract<47:40>(v3029)
  t509 = extract<39:32>(v3029)
  t510 = extract<31:24>(v3029)
  t511 = extract<23:16>(v3029)
  t512 = extract<15:8>(v3029)
  t513 = extract<63:56>(v3042)
  t514 = extract<55:48>(v3042)
  t515 = extract<47:40>(v3042)
  t516 = extract<39:32>(v3042)
  t517 = extract<31:24>(v3042)
  t518 = extract<23:16>(v3042)
  t519 = extract<15:8>(v3042)
  t520 = extract<63:56>(v3068)
  t521 = extract<55:48>(v3068)
  t522 = extract<47:40>(v3068)
  t523 = extract<39:32>(v3068)
  t524 = extract<31:24>(v3068)
  t525 = extract<23:16>(v3068)
  t526 = extract<15:8>(v3068)
  t527 = extract<63:56>(v3094)
  t528 = extract<55:48>(v3094)
  t529 = extract<47:40>(v3094)
  t530 = extract<39:32>(v3094)
  t531 = extract<31:24>(v3094)
  t532 = extract<23:16>(v3094)
  t533 = extract<15:8>(v3094)
  t534 = extract<63:56>(v3107)
  t535 = extract<55:48>(v3107)
  t536 = extract<47:40>(v3107)
  t537 = extract<39:32>(v3107)
  t538 = extract<31:24>(v3107)
  t539 = extract<23:16>(v3107)
  t540 = extract<15:8>(v3107)
  t541 = extract<63:56>(v3120)
  t542 = extract<55:48>(v3120)
  t543 = extract<47:40>(v3120)
  t544 = extract<39:32>(v3120)
  t545 = extract<31:24>(v3120)
  t546 = extract<23:16>(v3120)
  t547 = extract<15:8>(v3120)
  t548 = extract<63:56>(v3133)
  t549 = extract<55:48>(v3133)
  t550 = extract<47:40>(v3133)
  t551 = extract<39:32>(v3133)
  t552 = extract<31:24>(v3133)
  t553 = extract<23:16>(v3133)
  t554 = extract<15:8>(v3133)
  t555 = extract<63:56>(v3146)
  t556 = extract<55:48>(v3146)
  t557 = extract<47:40>(v3146)
  t558 = extract<39:32>(v3146)
  t559 = extract<31:24>(v3146)
  t560 = extract<23:16>(v3146)
  t561 = extract<15:8>(v3146)
  t562 = extract<63:56>(v3159)
  t563 = extract<55:48>(v3159)
  t564 = extract<47:40>(v3159)
  t565 = extract<39:32>(v3159)
  t566 = extract<31:24>(v3159)
  t567 = extract<23:16>(v3159)
  t568 = extract<15:8>(v3159)
  t569 = extract<63:56>(v3559)
  t570 = extract<55:48>(v3559)
  t571 = extract<47:40>(v3559)
  t572 = extract<39:32>(v3559)
  t573 = extract<31:24>(v3559)
  t574 = extract<23:16>(v3559)
  t575 = extract<15:8>(v3559)
  t576 = extract<63:56>(v3623)
  t577 = extract<55:48>(v3623)
  t578 = extract<47:40>(v3623)
  t579 = extract<39:32>(v3623)
  t580 = extract<31:24>(v3623)
  t581 = extract<23:16>(v3623)
  t582 = extract<15:8>(v3623)
  t583 = extract<63:56>(v3757)
  t584 = extract<55:48>(v3757)
  t585 = extract<47:40>(v3757)
  t586 = extract<39:32>(v3757)
  t587 = extract<31:24>(v3757)
  t588 = extract<23:16>(v3757)
  t589 = extract<15:8>(v3757)
  t590 = (0x6d2e48d1 - extract<31:0>(v3895))
  t591 = (v3897 + 0x2b5cf6de)
  t592 = (v3906 + extract<31:0>(v3895))
  t593 = extract<31:24>(v3919)
  t594 = extract<23:16>(v3919)
  t595 = extract<15:8>(v3919)
  t596 = extract<63:56>(v4121)
  t597 = extract<55:48>(v4121)
  t598 = extract<47:40>(v4121)
  t599 = extract<39:32>(v4121)
  t600 = extract<31:24>(v4121)
  t601 = extract<23:16>(v4121)
  t602 = extract<15:8>(v4121)
  t603 = extract<63:56>(v4251)
  t604 = extract<55:48>(v4251)
  t605 = extract<47:40>(v4251)
  t606 = extract<39:32>(v4251)
  t607 = extract<31:24>(v4251)
  t608 = extract<23:16>(v4251)
  t609 = extract<15:8>(v4251)
  t610 = (v5193 - v5200)
  t611 = (extract<31:0>(v5217) & extract<31:0>(v5140))
  t612 = (extract<31:0>(v5544) & 0x1)
  t613 = extract<63:56>(v5600)
  t614 = extract<55:48>(v5600)
  t615 = extract<47:40>(v5600)
  t616 = extract<39:32>(v5600)
  t617 = extract<31:24>(v5599)
  t618 = extract<23:16>(v5599)
  t619 = extract<15:8>(v5599)
  t620 = extract<63:56>(v5629)
  t621 = extract<55:48>(v5629)
  t622 = extract<47:40>(v5629)
  t623 = extract<39:32>(v5629)
  t624 = extract<31:24>(v5629)
  t625 = extract<23:16>(v5629)
  t626 = extract<15:8>(v5629)
  t627 = (extract<31:0>(v5997) & 0x1)
  t628 = extract<63:56>(v6056)
  t629 = extract<55:48>(v6056)
  t630 = extract<47:40>(v6056)
  t631 = extract<39:32>(v6056)
  t632 = extract<31:24>(v6056)
  t633 = extract<23:16>(v6056)
  t634 = extract<15:8>(v6056)
  t635 = extract<63:56>(v6000)
  t636 = extract<55:48>(v6000)
  t637 = extract<47:40>(v6000)
  t638 = extract<39:32>(v6000)
  t639 = extract<31:24>(v5999)
  t640 = extract<23:16>(v5999)
  t641 = extract<15:8>(v5999)
  t642 = (extract<31:0>(v6435) & 0x1)
  t643 = extract<63:56>(v6577)
  t644 = extract<55:48>(v6577)
  t645 = extract<47:40>(v6577)
  t646 = extract<39:32>(v6577)
  t647 = extract<31:24>(v6577)
  t648 = extract<23:16>(v6577)
  t649 = extract<15:8>(v6577)
  t650 = (v6602 - 0x4)
  t651 = (extract<31:0>(v6609) + zext<?>(v6618))
  t652 = extract<63:56>(v6692)
  t653 = extract<55:48>(v6692)
  t654 = extract<47:40>(v6692)
  t655 = extract<39:32>(v6692)
  t656 = extract<63:56>(v6640)
  t657 = extract<55:48>(v6640)
  t658 = extract<47:40>(v6640)
  t659 = extract<39:32>(v6640)
  t660 = extract<31:24>(v6640)
  t661 = extract<23:16>(v6640)
  t662 = extract<15:8>(v6640)
  t663 = extract<63:56>(v6880)
  t664 = extract<55:48>(v6880)
  t665 = extract<47:40>(v6880)
  t666 = extract<39:32>(v6880)
  t667 = extract<31:24>(v6880)
  t668 = extract<23:16>(v6880)
  t669 = extract<15:8>(v6880)
  t670 = extract<63:56>(v7190)
  t671 = extract<55:48>(v7190)
  t672 = extract<47:40>(v7190)
  t673 = extract<39:32>(v7190)
  t674 = extract<31:24>(v7190)
  t675 = extract<23:16>(v7190)
  t676 = extract<15:8>(v7190)
  t677 = extract<63:56>(v6571)
  t678 = extract<55:48>(v6571)
  t679 = extract<47:40>(v6571)
  t680 = extract<39:32>(v6571)
  t681 = extract<31:24>(v6437)
  t682 = extract<23:16>(v6437)
  t683 = extract<15:8>(v6437)
  t684 = extract<63:56>(v7295)
  t685 = extract<55:48>(v7295)
  t686 = extract<47:40>(v7295)
  t687 = extract<39:32>(v7295)
  t688 = extract<31:24>(v7295)
  t689 = extract<23:16>(v7295)
  t690 = extract<15:8>(v7295)
  t691 = extract<63:56>(v7428)
  t692 = extract<55:48>(v7428)
  t693 = extract<47:40>(v7428)
  t694 = extract<39:32>(v7428)
  t695 = extract<31:24>(v7428)
  t696 = extract<23:16>(v7428)
  t697 = extract<15:8>(v7428)
  t698 = extract<63:56>(v7477)
  t699 = extract<55:48>(v7477)
  t700 = extract<47:40>(v7477)
  t701 = extract<39:32>(v7477)
  t702 = extract<31:24>(v7477)
  t703 = extract<23:16>(v7477)
  t704 = extract<15:8>(v7477)
  t705 = extract<63:56>(v7282)
  t706 = extract<55:48>(v7282)
  t707 = extract<47:40>(v7282)
  t708 = extract<39:32>(v7282)
  t709 = extract<31:24>(v7282)
  t710 = extract<23:16>(v7282)
  t711 = extract<15:8>(v7282)
  t712 = extract<63:56>(v7702)
  t713 = extract<55:48>(v7702)
  t714 = extract<47:40>(v7702)
  t715 = extract<39:32>(v7702)
  t716 = extract<31:24>(v7702)
  t717 = extract<23:16>(v7702)
  t718 = extract<15:8>(v7702)
  t719 = extract<31:0>(v7606)
  t720 = extract<63:56>(v7791)
  t721 = extract<55:48>(v7791)
  t722 = extract<47:40>(v7791)
  t723 = extract<39:32>(v7791)
  t724 = extract<31:24>(v7791)
  t725 = extract<23:16>(v7791)
  t726 = extract<15:8>(v7791)
  t727 = extract<63:56>(v7826)
  t728 = extract<55:48>(v7826)
  t729 = extract<47:40>(v7826)
  t730 = extract<39:32>(v7826)
  t731 = extract<31:24>(v7826)
  t732 = extract<23:16>(v7826)
  t733 = extract<15:8>(v7826)
  t734 = extract<63:56>(v7839)
  t735 = extract<55:48>(v7839)
  t736 = extract<47:40>(v7839)
  t737 = extract<39:32>(v7839)
  t738 = extract<31:24>(v7839)
  t739 = extract<23:16>(v7839)
  t740 = extract<15:8>(v7839)
  t741 = extract<63:56>(v7858)
  t742 = extract<55:48>(v7858)
  t743 = extract<47:40>(v7858)
  t744 = extract<39:32>(v7858)
  t745 = extract<31:24>(v7858)
  t746 = extract<23:16>(v7858)
  t747 = extract<15:8>(v7858)
  t748 = extract<31:0>(v7875)
  t749 = (v7877 & 0x7ffffff)
  t750 = (v7888 & 0x103d440)
  t751 = (v7891 + v7891)
  t752 = extract<31:0>((0x503d440 + v7875))
  t753 = (v7908 & 0x7ffffff)
  t754 = -(v7899)
  t755 = extract<31:0>((v7875 + v7920))
  t756 = (v7928 + 0x503d440)
  t757 = (v7931 & 0x7ffffff)
  t758 = extract<31:0>(v7950)
  t759 = (v7957 & 0x7ffffff)
  t760 = (extract<31:0>(v7970) & 0x14a64e5)
  t761 = (v7940 - v7911)
  t762 = (v7911 - v7880)
  t763 = ((extract<31:0>(v7950) + 0xa53272) + zext<?>(v8004))
  t764 = (v8010 - v7977)
  t765 = (v8021 - extract<31:0>(v8000))
  t766 = (v8030 & 0x7ffffff)
  t767 = (v8010 & 0x7ffffff)
  t768 = (extract<31:0>(v8080) & 0x18c)
  t769 = (v7977 + extract<31:0>(v8000))
  t770 = (extract<31:0>(v8111) & extract<31:0>(v8000))
  t771 = (v8055 - v8063)
  t772 = (extract<31:0>(v8136) | v8113)
  t773 = (v8138 | v8087)
  t774 = (v8063 - v7960)
  t775 = extract<63:56>(v8164)
  t776 = extract<55:48>(v8164)
  t777 = extract<47:40>(v8164)
  t778 = extract<39:32>(v8164)
  t779 = extract<31:24>(v8164)
  t780 = extract<23:16>(v8164)
  t781 = extract<15:8>(v8164)
  t782 = extract<63:56>(v8177)
  t783 = extract<55:48>(v8177)
  t784 = extract<47:40>(v8177)
  t785 = extract<39:32>(v8177)
  t786 = extract<31:24>(v8177)
  t787 = extract<23:16>(v8177)
  t788 = extract<15:8>(v8177)
  t789 = extract<63:56>(v8190)
  t790 = extract<55:48>(v8190)
  t791 = extract<47:40>(v8190)
  t792 = extract<39:32>(v8190)
  t793 = extract<31:24>(v8190)
  t794 = extract<23:16>(v8190)
  t795 = extract<15:8>(v8190)
  t796 = extract<63:56>(v8203)
  t797 = extract<55:48>(v8203)
  t798 = extract<47:40>(v8203)
  t799 = extract<39:32>(v8203)
  t800 = extract<31:24>(v8203)
  t801 = extract<23:16>(v8203)
  t802 = extract<15:8>(v8203)
  t803 = extract<63:56>(v7378)
  t804 = extract<55:48>(v7378)
  t805 = extract<47:40>(v7378)
  t806 = extract<39:32>(v7378)
  t807 = extract<31:24>(v7378)
  t808 = extract<23:16>(v7378)
  t809 = extract<15:8>(v7378)
  t810 = extract<63:56>(v8227)
  t811 = extract<55:48>(v8227)
  t812 = extract<47:40>(v8227)
  t813 = extract<39:32>(v8227)
  t814 = extract<31:24>(v8227)
  t815 = extract<23:16>(v8227)
  t816 = extract<15:8>(v8227)
  t817 = extract<63:56>(v7598)
  t818 = extract<55:48>(v7598)
  t819 = extract<47:40>(v7598)
  t820 = extract<39:32>(v7598)
  t821 = extract<31:24>(v7598)
  t822 = extract<23:16>(v7598)
  t823 = extract<15:8>(v7598)
  t824 = extract<63:56>(v7624)
  t825 = extract<55:48>(v7624)
  t826 = extract<47:40>(v7624)
  t827 = extract<39:32>(v7624)
  t828 = extract<31:24>(v7624)
  t829 = extract<23:16>(v7624)
  t830 = extract<15:8>(v7624)
  t831 = extract<63:56>(v7678)
  t832 = extract<55:48>(v7678)
  t833 = extract<47:40>(v7678)
  t834 = extract<39:32>(v7678)
  t835 = extract<31:24>(v7678)
  t836 = extract<23:16>(v7678)
  t837 = extract<15:8>(v7678)
  t838 = extract<63:56>(v8273)
  t839 = extract<55:48>(v8273)
  t840 = extract<47:40>(v8273)
  t841 = extract<39:32>(v8273)
  t842 = extract<31:24>(v8273)
  t843 = extract<23:16>(v8273)
  t844 = extract<15:8>(v8273)
  t845 = extract<63:56>(v8286)
  t846 = extract<55:48>(v8286)
  t847 = extract<47:40>(v8286)
  t848 = extract<39:32>(v8286)
  t849 = extract<31:24>(v8286)
  t850 = extract<23:16>(v8286)
  t851 = extract<15:8>(v8286)
  t852 = (extract<31:0>(v8301) - v8146)
  t853 = (v8309 + 0xc6)
  t854 = extract<63:56>(v8447)
  t855 = extract<55:48>(v8447)
  t856 = extract<47:40>(v8447)
  t857 = extract<39:32>(v8447)
  t858 = extract<31:24>(v8447)
  t859 = extract<23:16>(v8447)
  t860 = extract<15:8>(v8447)
  t861 = extract<63:56>(v8514)
  t862 = extract<55:48>(v8514)
  t863 = extract<47:40>(v8514)
  t864 = extract<39:32>(v8514)
  t865 = extract<31:24>(v8514)
  t866 = extract<23:16>(v8514)
  t867 = extract<15:8>(v8514)
  t868 = extract<63:56>(v8757)
  t869 = extract<55:48>(v8757)
  t870 = extract<47:40>(v8757)
  t871 = extract<39:32>(v8757)
  t872 = extract<31:24>(v8757)
  t873 = extract<23:16>(v8757)
  t874 = extract<15:8>(v8757)
  t875 = extract<63:56>(v8733)
  t876 = extract<55:48>(v8733)
  t877 = extract<47:40>(v8733)
  t878 = extract<39:32>(v8733)
  t879 = extract<31:24>(v8733)
  t880 = extract<23:16>(v8733)
  t881 = extract<15:8>(v8733)
  t882 = extract<63:56>(v8755)
  t883 = extract<55:48>(v8755)
  t884 = extract<47:40>(v8755)
  t885 = extract<39:32>(v8755)
  t886 = extract<31:24>(v8755)
  t887 = extract<23:16>(v8755)
  t888 = extract<15:8>(v8755)
  t889 = extract<63:56>(v8741)
  t890 = extract<55:48>(v8741)
  t891 = extract<47:40>(v8741)
  t892 = extract<39:32>(v8741)
  t893 = extract<31:24>(v8741)
  t894 = extract<23:16>(v8741)
  t895 = extract<15:8>(v8741)
  t896 = extract<63:56>(v8773)
  t897 = extract<55:48>(v8773)
  t898 = extract<47:40>(v8773)
  t899 = extract<39:32>(v8773)
  t900 = extract<31:24>(v8773)
  t901 = extract<23:16>(v8773)
  t902 = extract<15:8>(v8773)
  t903 = extract<63:56>(v8771)
  t904 = extract<55:48>(v8771)
  t905 = extract<47:40>(v8771)
  t906 = extract<39:32>(v8771)
  t907 = extract<31:24>(v8771)
  t908 = extract<23:16>(v8771)
  t909 = extract<15:8>(v8771)
  t910 = (v9051 - 0x40)
  t911 = (v9051 - 0x320)
  t912 = extract<63:56>(v8990)
  t913 = extract<55:48>(v8990)
  t914 = extract<47:40>(v8990)
  t915 = extract<39:32>(v8990)
  t916 = extract<31:24>(v8990)
  t917 = extract<23:16>(v8990)
  t918 = extract<15:8>(v8990)
  t919 = extract<63:56>(v9051)
  t920 = extract<55:48>(v9051)
  t921 = extract<47:40>(v9051)
  t922 = extract<39:32>(v9051)
  t923 = extract<31:24>(v9051)
  t924 = extract<23:16>(v9051)
  t925 = extract<15:8>(v9051)
  t926 = extract<63:56>(v8988)
  t927 = extract<55:48>(v8988)
  t928 = extract<47:40>(v8988)
  t929 = extract<39:32>(v8988)
  t930 = extract<31:24>(v8988)
  t931 = extract<23:16>(v8988)
  t932 = extract<15:8>(v8988)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14185039f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140634b68: mov rbp, rsp
    rbp = v2783;

    // 0x140634b72: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140634b7d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140634b85: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x140634bec: mov r8, rcx
    r8 = v2927;

    // 0x140634bfd: mov rax, rcx
    rax = v2944;

    // 0x140634c10: or r8, r13
    r8 = v2878;

    // 0x140634c13: imul r10, r8
    r10 = v2964;

    // 0x140634c1d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140634c2f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140634c40: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140634c49: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140634c55: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140634c64: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140634c73: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140634c82: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140634c8e: mov r14, qword ptr [r12 + 0x100]
    r14 = v2055;

    // 0x140634c9d: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x140634ca9: mov rbx, qword ptr [r12 + 0x150]
    rbx = v2403;

    // 0x140634cb5: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x140634cc1: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x140634ccd: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2729;

    // 0x140634cf7: mov rbx, rcx
    rbx = v2944;

    // 0x140634d0a: imul r14, r8
    r14 = v3219;

    // 0x140634d2f: mov rbx, rcx
    rbx = v2944;

    // 0x140634d42: imul r14, r8
    r14 = v3281;

    // 0x140634d67: mov rbx, rcx
    rbx = v2944;

    // 0x140634d7a: imul r14, r8
    r14 = v3343;

    // 0x140634d9f: mov r11, rcx
    r11 = v2944;

    // 0x140634db2: imul rbx, r8
    rbx = v3405;

    // 0x140634dd7: mov r11, rcx
    r11 = v2944;

    // 0x140634dea: imul rbx, r8
    rbx = v3467;

    // 0x140634e0f: mov r11, rcx
    r11 = v2944;

    // 0x140634e22: imul rbx, r8
    rbx = v3529;

    // 0x140634e36: mov rax, qword ptr [rbp - 8]
    rax = v3120;

    // 0x140634e4b: mov r10, rcx
    r10 = v2944;

    // 0x140634e5e: imul r11, r8
    r11 = v3593;

    // 0x140634e72: mov r15, qword ptr [rbp - 0x60]
    r15 = v3133;

    // 0x140634e87: mov r10, rcx
    r10 = v2944;

    // 0x140634e9a: imul r11, r8
    r11 = v3657;

    // 0x140634ec0: mov r10, rcx
    r10 = v2944;

    // 0x140634ed3: imul r11, r8
    r11 = v3727;

    // 0x140634ee7: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3159;

    // 0x140634efc: mov r10, rdi
    r10 = v2818;

    // 0x140634f19: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2897;

    // 0x140634f1d: imul rbx, rsi
    rbx = v3801;

    // 0x140634f21: mov r11, qword ptr [rbp - 0x30]
    r11 = v3029;

    // 0x140634f25: sub r11, rdx
    r11 = t1;

    // 0x140634f28: sub r11, rbx
    r11 = t2;

    // 0x140634f2b: imul r11, r13
    r11 = v3825;

    // 0x140634f2f: add r11, rbx
    r11 = t3;

    // 0x140634f44: lea rbx, [r11 + rbp]
    rbx = t4;

    // 0x140634f48: add rbx, -0x90
    rbx = t5;

    // 0x140634f4f: neg r11
    r11 = t6;

    // 0x140634f52: imul r11, rdx
    r11 = v3874;

    // 0x140634f60: mov rax, qword ptr [rbp - 0x28]
    rax = v2999;

    // 0x140634f64: sub r14d, eax
    r14 = t7;

    // 0x140634f67: add r14d, 0x2b5cf6de
    r14 = t8;

    // 0x140634f6e: imul r14d, r13d
    r14 = t8;

    // 0x140634f72: add r14d, eax
    r14 = t9;

    // 0x140634f86: mov rbx, rcx
    rbx = v2944;

    // 0x140634f99: imul r14, r8
    r14 = v3956;

    // 0x140634fad: mov rax, qword ptr [rbx + r11]
    rax = t10;

    // 0x140634fc2: mov rbx, rcx
    rbx = v2944;

    // 0x140634fd5: imul r14, r8
    r14 = v4020;

    // 0x140634fe9: mov rax, qword ptr [r8 + r11]
    rax = t10;

    // 0x140635011: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2848;

    // 0x140635015: or rcx, rdx
    rcx = v3862;

    // 0x140635018: imul rcx, r11
    rcx = v4082;

    // 0x14063502c: mov rax, qword ptr [rbp - 0x38]
    rax = v3146;

    // 0x140635045: mov r14, rax
    r14 = v4136;

    // 0x140635055: mov rax, rsi
    rax = v3809;

    // 0x140635058: imul r8, rsi
    r8 = v4149;

    // 0x14063507c: imul rcx, r13
    rcx = v4190;

    // 0x140635090: sub r15, r8
    r15 = t11;

    // 0x14063509d: add rbx, r15
    rbx = t12;

    // 0x1406350ad: imul rbx, r13
    rbx = v4229;

    // 0x1406350b1: add r11, rbx
    r11 = t13;

    // 0x1406350c2: mov rsi, rdx
    rsi = v3862;

    // 0x1406350c9: imul rcx, rdx
    rcx = v4269;

    // 0x1406350de: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3055;

    // 0x1406350e5: mov r8, r15
    r8 = v4314;

    // 0x140635102: imul rcx, rax
    rcx = v4338;

    // 0x140635126: imul r8, r13
    r8 = v4377;

    // 0x140635163: imul r8, rsi
    r8 = v4456;

    // 0x140635194: mov rcx, rdx
    rcx = v4521;

    // 0x140635197: imul rcx, r13
    rcx = v4540;

    // 0x1406351d3: imul r8, rax
    r8 = v4605;

    // 0x140635207: mov rax, rbx
    rax = v4318;

    // 0x140635214: imul r11, r13
    r11 = v4644;

    // 0x140635259: imul r11, r13
    r11 = v4767;

    // 0x1406352a1: mov r13, qword ptr [rbp - 0x28]
    r13 = v2999;

    // 0x1406352a5: mov r12, r13
    r12 = v4853;

    // 0x1406352a8: xor r12, r14
    r12 = t14;

    // 0x1406352ab: imul r12, r14
    r12 = t15;

    // 0x1406352af: mov rcx, r12
    rcx = v4864;

    // 0x1406352b2: shr rcx, 0x3c
    rcx = t16;

    // 0x1406352b6: mov r11, r12
    r11 = v4864;

    // 0x1406352b9: shr r11, 0x20
    r11 = t17;

    // 0x1406352bd: shr r11, cl
    r11 = t18;

    // 0x1406352c0: mov rdx, qword ptr [rbp - 8]
    rdx = v3862;

    // 0x1406352c4: imul rbx, rdx
    rbx = v4806;

    // 0x1406352cb: xor r11, r12
    r11 = t19;

    // 0x1406352ce: imul r11, r14
    r11 = t20;

    // 0x1406352dc: mov r14, r13
    r14 = v4853;

    // 0x1406352df: mov rsi, r13
    rsi = v4853;

    // 0x1406352e2: xor r14, rbx
    r14 = t21;

    // 0x1406352e5: imul r14, rbx
    r14 = t22;

    // 0x1406352e9: mov rcx, r14
    rcx = v4931;

    // 0x1406352ec: shr rcx, 0x3c
    rcx = t23;

    // 0x1406352f0: mov r12, r14
    r12 = v4931;

    // 0x1406352f3: shr r12, 0x20
    r12 = t24;

    // 0x1406352f7: shr r12, cl
    r12 = t25;

    // 0x1406352fa: xor r12, r14
    r12 = t26;

    // 0x1406352fd: imul r12, rbx
    r12 = t27;

    // 0x140635301: xor r12, r11
    r12 = t28;

    // 0x14063530e: mov rax, rsi
    rax = v4922;

    // 0x140635311: xor rax, r13
    rax = t29;

    // 0x140635314: imul rax, r13
    rax = t30;

    // 0x140635318: mov rcx, rax
    rcx = v4989;

    // 0x14063531b: shr rcx, 0x3c
    rcx = t31;

    // 0x14063531f: mov r14, rax
    r14 = v4989;

    // 0x140635322: shr r14, 0x20
    r14 = t32;

    // 0x140635326: shr r14, cl
    r14 = t33;

    // 0x140635333: add rbx, r12
    rbx = t34;

    // 0x140635336: xor r14, rax
    r14 = t35;

    // 0x140635339: imul r14, r13
    r14 = t36;

    // 0x14063533d: xor r14, r11
    r14 = t37;

    // 0x14063534a: mov r12, rsi
    r12 = v4922;

    // 0x14063534d: xor r12, rax
    r12 = t38;

    // 0x140635350: imul r12, rax
    r12 = t39;

    // 0x140635354: mov rcx, r12
    rcx = v5057;

    // 0x140635357: shr rcx, 0x3c
    rcx = t40;

    // 0x14063535b: mov r13, r12
    r13 = v5057;

    // 0x14063535e: shr r13, 0x20
    r13 = t41;

    // 0x140635362: shr r13, cl
    r13 = t42;

    // 0x14063536f: xor rcx, r14
    rcx = t43;

    // 0x140635372: xor r13, r12
    r13 = t44;

    // 0x140635375: imul r13, rax
    r13 = t45;

    // 0x140635379: xor r13, r11
    r13 = t46;

    // 0x140635386: xor rax, r13
    rax = t47;

    // 0x140635389: imul r8, rdx
    r8 = v4731;

    // 0x140635390: or rax, rcx
    rax = t48;

    // 0x140635393: sete r14b
    r14 = t49;

    // 0x1406353a1: mov r12, rsi
    r12 = v4922;

    // 0x1406353a4: xor r12, rax
    r12 = t50;

    // 0x1406353a7: imul r12, rax
    r12 = t51;

    // 0x1406353ab: mov rcx, r12
    rcx = v5153;

    // 0x1406353ae: shr rcx, 0x3c
    rcx = t52;

    // 0x1406353b2: mov r13, r12
    r13 = v5153;

    // 0x1406353b5: shr r13, 0x20
    r13 = t53;

    // 0x1406353b9: shr r13, cl
    r13 = t54;

    // 0x1406353bc: xor r13, r12
    r13 = t55;

    // 0x1406353bf: imul r13, rax
    r13 = t56;

    // 0x1406353c3: xor r13, r11
    r13 = t57;

    // 0x1406353d6: sete r11b
    r11 = t58;

    // 0x1406353da: and r11d, r14d
    r11 = t59;

    // 0x1406353dd: imul r11, rbx
    r11 = t60;

    // 0x1406353eb: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3014;

    // 0x1406353f2: mov r12, rsi
    r12 = v5233;

    // 0x1406353f5: xor r12, r14
    r12 = t61;

    // 0x1406353f8: imul r12, r14
    r12 = t62;

    // 0x1406353fc: mov rcx, r12
    rcx = v5244;

    // 0x1406353ff: shr rcx, 0x3c
    rcx = t63;

    // 0x140635403: mov rbx, r12
    rbx = v5244;

    // 0x140635406: shr rbx, 0x20
    rbx = t64;

    // 0x14063540a: shr rbx, cl
    rbx = t65;

    // 0x140635417: mov rax, rsi
    rax = v5233;

    // 0x14063541a: xor rax, rdx
    rax = t66;

    // 0x14063541d: imul rax, rdx
    rax = t67;

    // 0x140635421: mov rcx, rax
    rcx = v5284;

    // 0x140635424: shr rcx, 0x3c
    rcx = t68;

    // 0x140635428: mov r13, rax
    r13 = v5284;

    // 0x14063542b: shr r13, 0x20
    r13 = t69;

    // 0x14063542f: shr r13, cl
    r13 = t70;

    // 0x140635432: xor rbx, r12
    rbx = t71;

    // 0x140635435: imul rbx, r14
    rbx = t72;

    // 0x140635439: xor r13, rax
    r13 = t73;

    // 0x14063543c: imul r13, rdx
    r13 = t74;

    // 0x140635440: xor r13, rbx
    r13 = t75;

    // 0x14063544d: xor r14, r13
    r14 = t76;

    // 0x14063545a: mov rdx, rsi
    rdx = v5233;

    // 0x14063545d: xor rdx, rax
    rdx = t77;

    // 0x140635460: imul rdx, rax
    rdx = t78;

    // 0x140635464: mov rcx, rdx
    rcx = v5362;

    // 0x140635467: shr rcx, 0x3c
    rcx = t79;

    // 0x14063546b: mov r13, rdx
    r13 = v5362;

    // 0x14063546e: shr r13, 0x20
    r13 = t80;

    // 0x140635472: shr r13, cl
    r13 = t81;

    // 0x140635475: xor r13, rdx
    r13 = t82;

    // 0x140635478: imul r13, rax
    r13 = t83;

    // 0x14063547c: xor r13, rbx
    r13 = t84;

    // 0x140635489: xor r12, r13
    r12 = t85;

    // 0x140635496: mov rdx, rsi
    rdx = v5233;

    // 0x140635499: xor rdx, rax
    rdx = t86;

    // 0x14063549c: imul rdx, rax
    rdx = t87;

    // 0x1406354a0: mov rcx, rdx
    rcx = v5429;

    // 0x1406354a3: shr rcx, 0x3c
    rcx = t88;

    // 0x1406354a7: mov r13, rdx
    r13 = v5429;

    // 0x1406354aa: shr r13, 0x20
    r13 = t89;

    // 0x1406354ae: shr r13, cl
    r13 = t90;

    // 0x1406354b1: or r12, r14
    r12 = t91;

    // 0x1406354b4: xor r13, rdx
    r13 = t92;

    // 0x1406354b7: imul r13, rax
    r13 = t93;

    // 0x1406354bb: xor r13, rbx
    r13 = t94;

    // 0x1406354c8: xor rax, r13
    rax = t95;

    // 0x1406354cb: mov r13, qword ptr [rbp - 0x10]
    r13 = v2897;

    // 0x1406354df: sub r14, r11
    r14 = t96;

    // 0x1406354ec: imul r14, rcx
    r14 = v5505;

    // 0x1406354f2: or rax, r12
    rax = t97;

    // 0x1406354f5: sete dil
    rdi = t98;

    // 0x140635503: mov rdx, rsi
    rdx = v5233;

    // 0x140635506: xor rdx, rax
    rdx = t99;

    // 0x140635509: imul rdx, rax
    rdx = t100;

    // 0x14063550d: mov rcx, rdx
    rcx = v5557;

    // 0x140635510: shr rcx, 0x3c
    rcx = t101;

    // 0x140635514: mov rsi, rdx
    rsi = v5557;

    // 0x140635517: shr rsi, 0x20
    rsi = t102;

    // 0x14063551b: shr rsi, cl
    rsi = t103;

    // 0x14063551e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4702;

    // 0x140635526: and edi, r13d
    rdi = t104;

    // 0x14063552d: xor rsi, rdx
    rsi = t105;

    // 0x140635530: imul rsi, rax
    rsi = t106;

    // 0x140635534: xor rsi, rbx
    rsi = t107;

    // 0x14063553e: add r14, r11
    r14 = t108;

    // 0x140635541: mov rax, rsi
    rax = v5629;

    // 0x140635544: sub rax, r14
    rax = t109;

    // 0x140635551: add rdx, rax
    rdx = t110;

    // 0x140635554: imul rdx, rdi
    rdx = t111;

    // 0x140635558: add rdx, r14
    rdx = t112;

    // 0x140635565: mov r8, qword ptr [rbp - 0x30]
    r8 = v3029;

    // 0x140635569: mov r11, r8
    r11 = v5689;

    // 0x14063556c: xor r11, rsi
    r11 = t113;

    // 0x14063556f: imul r11, rsi
    r11 = t114;

    // 0x140635573: mov rcx, r11
    rcx = v5700;

    // 0x140635576: shr rcx, 0x3c
    rcx = t115;

    // 0x14063557a: mov r10, r11
    r10 = v5700;

    // 0x14063557d: shr r10, 0x20
    r10 = t116;

    // 0x140635581: shr r10, cl
    r10 = t117;

    // 0x14063558e: mov rbx, r8
    rbx = v5689;

    // 0x140635591: mov rdi, r8
    rdi = v5689;

    // 0x140635594: xor rbx, rax
    rbx = t118;

    // 0x140635597: imul rbx, rax
    rbx = t119;

    // 0x14063559b: mov rcx, rbx
    rcx = v5742;

    // 0x14063559e: shr rcx, 0x3c
    rcx = t120;

    // 0x1406355a2: mov r8, rbx
    r8 = v5742;

    // 0x1406355a5: shr r8, 0x20
    r8 = t121;

    // 0x1406355a9: shr r8, cl
    r8 = t122;

    // 0x1406355ac: xor r10, r11
    r10 = t123;

    // 0x1406355af: imul r10, rsi
    r10 = t124;

    // 0x1406355b3: xor r8, rbx
    r8 = t125;

    // 0x1406355b6: imul r8, rax
    r8 = t126;

    // 0x1406355ba: xor r10, r8
    r10 = t127;

    // 0x1406355c7: xor rsi, r10
    rsi = t128;

    // 0x1406355d4: mov r10, rdi
    r10 = v5733;

    // 0x1406355d7: xor r10, rax
    r10 = t129;

    // 0x1406355da: imul r10, rax
    r10 = t130;

    // 0x1406355de: mov rcx, r10
    rcx = v5820;

    // 0x1406355e1: shr rcx, 0x3c
    rcx = t131;

    // 0x1406355e5: mov r11, r10
    r11 = v5820;

    // 0x1406355e8: shr r11, 0x20
    r11 = t132;

    // 0x1406355ec: shr r11, cl
    r11 = t133;

    // 0x1406355ef: xor r11, r10
    r11 = t134;

    // 0x1406355f2: imul r11, rax
    r11 = t135;

    // 0x1406355f6: xor r11, r8
    r11 = t136;

    // 0x140635603: xor r10, r11
    r10 = t137;

    // 0x140635610: mov r11, rdi
    r11 = v5733;

    // 0x140635613: xor r11, rax
    r11 = t138;

    // 0x140635616: imul r11, rax
    r11 = t139;

    // 0x14063561a: mov rcx, r11
    rcx = v5887;

    // 0x14063561d: shr rcx, 0x3c
    rcx = t140;

    // 0x140635621: mov rbx, r11
    rbx = v5887;

    // 0x140635624: shr rbx, 0x20
    rbx = t141;

    // 0x140635628: shr rbx, cl
    rbx = t142;

    // 0x14063562b: or r10, rsi
    r10 = t143;

    // 0x14063562e: xor rbx, r11
    rbx = t144;

    // 0x140635631: imul rbx, rax
    rbx = t145;

    // 0x140635635: xor rbx, r8
    rbx = t146;

    // 0x140635642: xor rax, rbx
    rax = t147;

    // 0x140635645: mov r11, qword ptr [rbp - 0x18]
    r11 = v2878;

    // 0x140635659: sub rsi, rdx
    rsi = t148;

    // 0x140635663: imul rsi, rcx
    rsi = v5963;

    // 0x140635667: or rax, r10
    rax = t149;

    // 0x140635670: sete r15b
    r15 = t150;

    // 0x140635674: and r15d, r11d
    r15 = t151;

    // 0x140635681: xor rdi, rax
    rdi = t152;

    // 0x140635684: imul rdi, rax
    rdi = t153;

    // 0x140635688: mov rcx, rdi
    rcx = v6016;

    // 0x14063568b: shr rcx, 0x3c
    rcx = t154;

    // 0x14063568f: mov r10, rdi
    r10 = v6016;

    // 0x140635692: shr r10, 0x20
    r10 = t155;

    // 0x140635696: shr r10, cl
    r10 = t156;

    // 0x140635699: xor r10, rdi
    r10 = t157;

    // 0x14063569c: imul r10, rax
    r10 = t158;

    // 0x1406356a0: xor r10, r8
    r10 = t159;

    // 0x1406356aa: mov rax, r10
    rax = v6056;

    // 0x1406356ad: sub rax, rdx
    rax = t160;

    // 0x1406356b0: sub rax, rsi
    rax = t161;

    // 0x1406356bd: add rdi, rax
    rdi = t162;

    // 0x1406356ca: mov r12, qword ptr [rbp - 0x80]
    r12 = v3042;

    // 0x1406356ce: mov r11, r12
    r11 = v6104;

    // 0x1406356d1: xor r11, r10
    r11 = t163;

    // 0x1406356d4: imul r11, r10
    r11 = t164;

    // 0x1406356d8: mov rcx, r11
    rcx = v6115;

    // 0x1406356db: shr rcx, 0x3c
    rcx = t165;

    // 0x1406356df: mov r8, r11
    r8 = v6115;

    // 0x1406356e2: shr r8, 0x20
    r8 = t166;

    // 0x1406356e6: shr r8, cl
    r8 = t167;

    // 0x1406356f3: mov rbx, r12
    rbx = v6104;

    // 0x1406356f6: xor rbx, rax
    rbx = t168;

    // 0x1406356f9: imul rbx, rax
    rbx = t169;

    // 0x1406356fd: mov rcx, rbx
    rcx = v6155;

    // 0x140635700: shr rcx, 0x3c
    rcx = t170;

    // 0x140635704: mov r14, rbx
    r14 = v6155;

    // 0x140635707: shr r14, 0x20
    r14 = t171;

    // 0x14063570b: shr r14, cl
    r14 = t172;

    // 0x14063570e: xor r8, r11
    r8 = t173;

    // 0x140635711: imul r8, r10
    r8 = t174;

    // 0x140635715: xor r14, rbx
    r14 = t175;

    // 0x140635718: imul r14, rax
    r14 = t176;

    // 0x14063571c: xor r14, r8
    r14 = t177;

    // 0x140635729: xor r10, r14
    r10 = t178;

    // 0x140635736: mov r11, r12
    r11 = v6104;

    // 0x140635739: xor r11, rax
    r11 = t179;

    // 0x14063573c: imul r11, rax
    r11 = t180;

    // 0x140635740: mov rcx, r11
    rcx = v6233;

    // 0x140635743: shr rcx, 0x3c
    rcx = t181;

    // 0x140635747: mov r14, r11
    r14 = v6233;

    // 0x14063574a: shr r14, 0x20
    r14 = t182;

    // 0x14063574e: shr r14, cl
    r14 = t183;

    // 0x140635751: xor r14, r11
    r14 = t184;

    // 0x140635754: imul r14, rax
    r14 = t185;

    // 0x140635758: xor r14, r8
    r14 = t186;

    // 0x140635765: xor rbx, r14
    rbx = t187;

    // 0x140635772: mov r11, r12
    r11 = v6104;

    // 0x140635775: xor r11, rax
    r11 = t188;

    // 0x140635778: imul r11, rax
    r11 = t189;

    // 0x14063577c: mov rcx, r11
    rcx = v6300;

    // 0x14063577f: shr rcx, 0x3c
    rcx = t190;

    // 0x140635783: mov r14, r11
    r14 = v6300;

    // 0x140635786: shr r14, 0x20
    r14 = t191;

    // 0x14063578a: shr r14, cl
    r14 = t192;

    // 0x14063578d: or rbx, r10
    rbx = t193;

    // 0x140635790: xor r14, r11
    r14 = t194;

    // 0x140635793: imul r14, rax
    r14 = t195;

    // 0x140635797: xor r14, r8
    r14 = t196;

    // 0x1406357a4: xor rax, r14
    rax = t197;

    // 0x1406357ae: imul rdi, r15
    rdi = t198;

    // 0x1406357b2: mov r14, qword ptr [rbp - 8]
    r14 = v3862;

    // 0x1406357bc: lea r10, [rsi + rdi]
    r10 = t199;

    // 0x1406357c0: add r10, rdx
    r10 = t200;

    // 0x1406357cd: sub r11, r10
    r11 = t201;

    // 0x1406357d7: imul r11, rcx
    r11 = v6401;

    // 0x1406357db: or rax, rbx
    rax = t202;

    // 0x1406357e4: sete r15b
    r15 = t203;

    // 0x1406357e8: and r15d, r14d
    r15 = t204;

    // 0x1406357f5: mov rbx, r12
    rbx = v6104;

    // 0x1406357f8: xor rbx, rax
    rbx = t205;

    // 0x1406357fb: imul rbx, rax
    rbx = t206;

    // 0x1406357ff: mov rcx, rbx
    rcx = v6456;

    // 0x140635802: shr rcx, 0x3c
    rcx = t207;

    // 0x140635806: mov r14, rbx
    r14 = v6456;

    // 0x140635809: shr r14, 0x20
    r14 = t208;

    // 0x14063580d: shr r14, cl
    r14 = t209;

    // 0x140635810: xor r14, rbx
    r14 = t210;

    // 0x140635813: imul r14, rax
    r14 = t211;

    // 0x140635817: xor r14, r8
    r14 = t212;

    // 0x14063581a: sub r14, rdx
    r14 = t213;

    // 0x14063581d: sub r14, rsi
    r14 = t214;

    // 0x140635820: sub r14, rdi
    r14 = t215;

    // 0x140635823: sub r14, r11
    r14 = t216;

    // 0x140635830: add rax, r14
    rax = t217;

    // 0x140635833: add r10, qword ptr [rbp - 0xb8]
    r10 = t218;

    // 0x14063583a: add r10, r11
    r10 = t219;

    // 0x140635847: add rcx, r10
    rcx = t220;

    // 0x14063584a: mov r13, r15
    r13 = v6438;

    // 0x14063584d: imul rax, r15
    rax = t221;

    // 0x140635851: add rcx, rax
    rcx = t222;

    // 0x14063585b: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3986;

    // 0x14063585f: lea rax, [rbx + 4]
    rax = t223;

    // 0x14063586d: and rcx, rax
    rcx = t224;

    // 0x140635870: shr rbx, 0x23
    rbx = t225;

    // 0x140635878: adc ebx, 0
    rbx = t226;

    // 0x14063587b: shl rbx, 0x23
    rbx = t227;

    // 0x14063587f: or rbx, rcx
    rbx = t228;

    // 0x140635887: mov r10, qword ptr [rbp - 0x28]
    r10 = v2999;

    // 0x14063588b: sub r10, rbx
    r10 = t229;

    // 0x140635898: mov r11, qword ptr [rbp - 0x40]
    r11 = v2927;

    // 0x14063589c: or r11, rax
    r11 = v6663;

    // 0x14063589f: mov rax, r11
    rax = v6683;

    // 0x1406358a2: or rax, qword ptr [rbp - 0x20]
    rax = v5600;

    // 0x1406358aa: mov rcx, r10
    rcx = v6653;

    // 0x1406358ad: imul rcx, rax
    rcx = t230;

    // 0x1406358b1: lea rax, [rcx + rbx]
    rax = t231;

    // 0x1406358bc: sub r12, rax
    r12 = t232;

    // 0x1406358bf: imul r12, qword ptr [rbp - 0x10]
    r12 = v6729;

    // 0x1406358c4: sub r10, rcx
    r10 = t233;

    // 0x1406358c7: sub r10, r12
    r10 = t234;

    // 0x1406358e8: mov r8, r15
    r8 = v6776;

    // 0x1406358eb: sub r8, rbx
    r8 = t235;

    // 0x1406358ee: sub r8, rcx
    r8 = t236;

    // 0x1406358f1: add rax, r12
    rax = t237;

    // 0x1406358f4: sub r8, r12
    r8 = t238;

    // 0x1406358f7: mov rdx, r10
    rdx = v6749;

    // 0x1406358fa: mov rcx, r10
    rcx = v6749;

    // 0x1406358fd: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6000;

    // 0x140635904: imul rcx, rdi
    rcx = t239;

    // 0x140635908: add rax, rcx
    rax = t240;

    // 0x14063590b: sub r8, rcx
    r8 = t241;

    // 0x14063590e: sub rdx, rcx
    rdx = t242;

    // 0x140635911: mov rcx, rdx
    rcx = v6844;

    // 0x140635914: imul r8, qword ptr [rbp - 0x18]
    r8 = v6836;

    // 0x140635919: add rax, r8
    rax = t243;

    // 0x14063591c: sub rcx, r8
    rcx = t244;

    // 0x14063591f: imul rcx, r13
    rcx = t245;

    // 0x140635923: mov rbx, r13
    rbx = v6571;

    // 0x140635926: add rcx, rax
    rcx = t246;

    // 0x1406359b1: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3014;

    // 0x1406359b8: lea r10, [r9 + r12]
    r10 = t247;

    // 0x1406359bc: mov r14, qword ptr [rbp - 8]
    r14 = v6692;

    // 0x1406359c0: imul r14, r10
    r14 = t248;

    // 0x1406359ca: xor rax, qword ptr [rbp - 0x50]
    rax = t249;

    // 0x1406359ce: shr rax, cl
    rax = t250;

    // 0x1406359d1: add rax, r9
    rax = t251;

    // 0x1406359d4: sub rax, r14
    rax = t252;

    // 0x1406359d7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5971;

    // 0x1406359db: imul rax, rsi
    rax = v7066;

    // 0x1406359df: add r9, qword ptr [rbp - 0x38]
    r9 = t253;

    // 0x1406359e3: sub r9, r14
    r9 = t254;

    // 0x1406359e6: lea rcx, [r14 + rax]
    rcx = t255;

    // 0x1406359ea: sub r9, rax
    r9 = t256;

    // 0x1406359ed: sub r10, rcx
    r10 = t257;

    // 0x1406359f0: add rdx, rcx
    rdx = t258;

    // 0x1406359f3: mov rax, r10
    rax = v7106;

    // 0x1406359f6: mov r14, rdi
    r14 = v6822;

    // 0x1406359f9: imul rax, rdi
    rax = t259;

    // 0x1406359fd: sub r9, rax
    r9 = t260;

    // 0x140635a00: sub r10, rax
    r10 = t261;

    // 0x140635a03: add rdx, rax
    rdx = t262;

    // 0x140635a06: mov r8, qword ptr [rbp - 0x18]
    r8 = v6409;

    // 0x140635a0a: imul r9, r8
    r9 = v7130;

    // 0x140635a0e: sub r10, r9
    r10 = t263;

    // 0x140635a11: add rdx, r9
    rdx = t264;

    // 0x140635a1e: add rdi, rdx
    rdi = t265;

    // 0x140635a21: imul r10, r13
    r10 = t266;

    // 0x140635a25: add rdi, r10
    rdi = t267;

    // 0x140635a2f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3029;

    // 0x140635a33: mov r10, qword ptr [rbp - 0x48]
    r10 = v3986;

    // 0x140635a37: sub rdx, r10
    rdx = t268;

    // 0x140635a3a: or r11, rsi
    r11 = v7074;

    // 0x140635a3d: mov rdi, r13
    rdi = v6571;

    // 0x140635a47: or rdi, r8
    rdi = t269;

    // 0x140635a4a: mov rcx, r14
    rcx = v7124;

    // 0x140635a4d: mov r13, qword ptr [rbp - 0x20]
    r13 = v5600;

    // 0x140635a51: or rcx, r13
    rcx = t270;

    // 0x140635a54: or rcx, r11
    rcx = t271;

    // 0x140635a57: mov rax, r11
    rax = v7221;

    // 0x140635a5a: or rax, r13
    rax = t272;

    // 0x140635a5d: or rax, rdi
    rax = t273;

    // 0x140635a60: mov r9, rdi
    r9 = v7241;

    // 0x140635a63: or rax, r14
    rax = t274;

    // 0x140635a66: imul rdx, rax
    rdx = t275;

    // 0x140635a6a: add rdx, r10
    rdx = t276;

    // 0x140635a71: mov r11, qword ptr [rbp - 0x80]
    r11 = v3042;

    // 0x140635a75: sub r11, r12
    r11 = t277;

    // 0x140635a78: imul rcx, r11
    rcx = t278;

    // 0x140635a7c: sub r15, r12
    r15 = t279;

    // 0x140635a7f: lea rdx, [rcx + r12]
    rdx = t280;

    // 0x140635a83: sub r15, rcx
    r15 = t281;

    // 0x140635a86: sub r11, rcx
    r11 = t282;

    // 0x140635a89: imul r15, r8
    r15 = v7338;

    // 0x140635a8d: add rdx, r15
    rdx = t283;

    // 0x140635a90: sub r11, r15
    r11 = t284;

    // 0x140635a93: imul r11, rbx
    r11 = t285;

    // 0x140635a97: add r11, rdx
    r11 = t286;

    // 0x140635ab2: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6663;

    // 0x140635ab6: or rdi, qword ptr [rbp - 0x58]
    rdi = v2848;

    // 0x140635aba: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3133;

    // 0x140635abe: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3068;

    // 0x140635ac5: sub rdx, rsi
    rdx = t287;

    // 0x140635ac8: imul rdx, rax
    rdx = t288;

    // 0x140635acc: add rdx, rsi
    rdx = t289;

    // 0x140635ad3: mov rdx, rsi
    rdx = v7414;

    // 0x140635ad6: sub rdx, rcx
    rdx = t290;

    // 0x140635ad9: mov rsi, rdi
    rsi = v7405;

    // 0x140635adc: or rsi, r14
    rsi = v7124;

    // 0x140635adf: or rsi, r9
    rsi = t291;

    // 0x140635ae2: imul rsi, rdx
    rsi = t292;

    // 0x140635ae6: add rsi, rcx
    rsi = t293;

    // 0x140635aed: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3081;

    // 0x140635b08: mov rdi, qword ptr [rbp - 8]
    rdi = v6692;

    // 0x140635b0c: mov r10, rdi
    r10 = v7516;

    // 0x140635b0f: imul r10, rdx
    r10 = t294;

    // 0x140635b13: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4521;

    // 0x140635b1a: sub rsi, r10
    rsi = t295;

    // 0x140635b1d: mov r15, qword ptr [rbp - 0x10]
    r15 = v5971;

    // 0x140635b21: imul rsi, r15
    rsi = v7526;

    // 0x140635b25: mov rcx, r9
    rcx = v7282;

    // 0x140635b28: mov rbx, r9
    rbx = v7282;

    // 0x140635b2f: or rcx, r14
    rcx = t296;

    // 0x140635b32: sub rdx, r10
    rdx = t297;

    // 0x140635b35: sub rdx, rsi
    rdx = t298;

    // 0x140635b38: imul rdx, rcx
    rdx = t299;

    // 0x140635b3c: add r10, qword ptr [rbp - 0x120]
    r10 = t300;

    // 0x140635b43: add r10, rsi
    r10 = t301;

    // 0x140635b46: add r10, rdx
    r10 = t302;

    // 0x140635b49: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3094;

    // 0x140635b4d: mov r12, rdx
    r12 = v7606;

    // 0x140635b50: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4050;

    // 0x140635b57: sub r12, rcx
    r12 = t303;

    // 0x140635b5a: imul r12, rax
    r12 = t304;

    // 0x140635b5e: add r12, rcx
    r12 = t305;

    // 0x140635b61: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3107;

    // 0x140635b68: mov r9, qword ptr [rbp - 0x150]
    r9 = v3172;

    // 0x140635b6f: sub rcx, r9
    rcx = t306;

    // 0x140635b72: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5513;

    // 0x140635b79: or rsi, r15
    rsi = v7644;

    // 0x140635b7c: or rsi, r13
    rsi = t307;

    // 0x140635b7f: or rsi, rbx
    rsi = t308;

    // 0x140635b82: or rsi, r14
    rsi = t309;

    // 0x140635b85: imul rsi, rcx
    rsi = t310;

    // 0x140635b89: add rsi, r9
    rsi = t311;

    // 0x140635b8c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3146;

    // 0x140635b90: mov r9, qword ptr [rbp - 0xe8]
    r9 = v6640;

    // 0x140635b97: sub rcx, r9
    rcx = t312;

    // 0x140635b9a: imul rcx, rax
    rcx = t313;

    // 0x140635b9e: add rcx, r9
    rcx = t314;

    // 0x140635bc7: mov r9d, edx
    r9 = t315;

    // 0x140635bca: xor r9, rcx
    r9 = t316;

    // 0x140635bcd: and r9, rax
    r9 = t317;

    // 0x140635be2: mov rax, qword ptr [rbp - 0x68]
    rax = v3159;

    // 0x140635be6: add rax, rdx
    rax = t318;

    // 0x140635be9: mov rcx, rdi
    rcx = v7516;

    // 0x140635bec: imul rcx, rax
    rcx = t319;

    // 0x140635bf4: add r9, rdx
    r9 = t320;

    // 0x140635bf7: sub r9, rcx
    r9 = t321;

    // 0x140635bfa: imul r9, r15
    r9 = v7814;

    // 0x140635bfe: lea rdx, [rcx + r9]
    rdx = t322;

    // 0x140635c06: sub rax, rdx
    rax = t323;

    // 0x140635c0d: imul rax, r14
    rax = t324;

    // 0x140635c1b: mov r15, qword ptr [rbp - 0x80]
    r15 = v3042;

    // 0x140635c1f: mov ebx, r15d
    rbx = t325;

    // 0x140635c22: and ebx, r8d
    rbx = t326;

    // 0x140635c25: mov eax, r15d
    rax = t327;

    // 0x140635c28: and eax, 0x103d440
    rax = t328;

    // 0x140635c2d: add eax, eax
    rax = t329;

    // 0x140635c2f: lea edx, [r15 + 0x503d440]
    rdx = t330;

    // 0x140635c36: and edx, r8d
    rdx = t331;

    // 0x140635c39: neg eax
    rax = t332;

    // 0x140635c3b: lea r14d, [r15 + rax]
    r14 = t333;

    // 0x140635c3f: add r14d, 0x503d440
    r14 = t334;

    // 0x140635c46: and r14d, r8d
    r14 = t335;

    // 0x140635c49: mov rax, r15
    rax = v7875;

    // 0x140635c4c: shr rax, 0x1b
    rax = t336;

    // 0x140635c50: mov r13d, eax
    r13 = t337;

    // 0x140635c53: and r13d, r8d
    r13 = t338;

    // 0x140635c56: mov rcx, r15
    rcx = v7875;

    // 0x140635c59: shr rcx, 0x1a
    rcx = t339;

    // 0x140635c5d: and ecx, 0x14a64e5
    rcx = t340;

    // 0x140635c68: seta dil
    rdi = t341;

    // 0x140635c6e: adc eax, 0xa53272
    rax = t342;

    // 0x140635c73: mov edx, eax
    rdx = t342;

    // 0x140635c75: sub edx, ecx
    rdx = t343;

    // 0x140635c77: sub edx, edi
    rdx = t344;

    // 0x140635c79: mov ebx, edx
    rbx = t344;

    // 0x140635c7b: shl rdx, 0x1b
    rdx = t345;

    // 0x140635c7f: or r14, rdx
    r14 = t346;

    // 0x140635c82: and ebx, r8d
    rbx = t347;

    // 0x140635c85: and eax, r8d
    rax = t348;

    // 0x140635c88: mov r8, r15
    r8 = v7875;

    // 0x140635c8b: shr r8, 0x36
    r8 = t349;

    // 0x140635c8f: shr r15, 0x35
    r15 = t350;

    // 0x140635c93: and r15d, 0x18c
    r15 = t351;

    // 0x140635c9c: add ecx, edi
    rcx = t352;

    // 0x140635c9e: sete dl
    rdx = t353;

    // 0x140635ca1: and edx, edi
    rdx = t354;

    // 0x140635ca7: seta cl
    rcx = t355;

    // 0x140635caa: or ecx, edx
    rcx = t356;

    // 0x140635cac: or ecx, r15d
    rcx = t357;

    // 0x140635cb2: mov rax, qword ptr [rbp - 0x128]
    rax = v2673;

    // 0x140635cb9: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v6577;

    // 0x140635cc3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6880;

    // 0x140635ccb: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7190;

    // 0x140635cd6: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7295;

    // 0x140635ce5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7477;

    // 0x140635d05: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7428;

    // 0x140635d10: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7702;

    // 0x140635d1b: mov r12, rax
    r12 = v8162;

    // 0x140635d1e: adc r8w, 0
    r8 = t358;

    // 0x140635d23: sub r8d, ecx
    r8 = t359;

    // 0x140635d30: and rax, r14
    rax = t360;

    // 0x140635d33: add rax, qword ptr [rbp - 0x48]
    rax = t361;

    // 0x140635d37: add r8d, 0xc6
    r8 = t362;

    // 0x140635d3e: shl r8, 0x36
    r8 = t363;

    // 0x140635d42: add rax, r8
    rax = t364;

    // 0x140635d45: sub rax, qword ptr [rbp - 8]
    rax = t365;

    // 0x140635d49: sub rax, r9
    rax = t366;

    // 0x140635d4c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7858;

    // 0x140635d50: sub rax, rsi
    rax = t367;

    // 0x140635d53: imul rax, qword ptr [rbp - 0x18]
    rax = v8377;

    // 0x140635d58: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7839;

    // 0x140635d5c: sub rcx, rsi
    rcx = t368;

    // 0x140635d5f: sub rcx, rax
    rcx = t369;

    // 0x140635d62: imul rcx, qword ptr [rbp - 0xe0]
    rcx = t370;

    // 0x140635d6a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6949;

    // 0x140635d6e: add rdx, qword ptr [rbp - 0x58]
    rdx = t371;

    // 0x140635d72: add rdx, rsi
    rdx = t372;

    // 0x140635d75: add rdx, rax
    rdx = t373;

    // 0x140635d82: add rax, rdx
    rax = t374;

    // 0x140635d85: add rax, rcx
    rax = t375;

    // 0x140635d90: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5629;

    // 0x140635d97: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6056;

    // 0x140635d9e: sub rdx, rcx
    rdx = t376;

    // 0x140635dab: add rax, rdx
    rax = t377;

    // 0x140635dae: add rcx, qword ptr [rbp - 0xb8]
    rcx = t378;

    // 0x140635db5: mov rdx, rcx
    rdx = v8488;

    // 0x140635dc2: add rcx, rdx
    rcx = t379;

    // 0x140635dc5: mov r8, qword ptr [rbp - 0x98]
    r8 = v6000;

    // 0x140635dcc: imul rax, r8
    rax = t380;

    // 0x140635dd0: add rcx, rax
    rcx = t381;

    // 0x140635de5: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5513;

    // 0x140635dec: imul rax, rcx
    rax = v8533;

    // 0x140635e01: imul rdi, rcx
    rdi = v8543;

    // 0x140635e12: imul rcx, qword ptr [rbp - 0x20]
    rcx = t382;

    // 0x140635e17: sub rdi, rcx
    rdi = t383;

    // 0x140635e24: add rdx, rdi
    rdx = t384;

    // 0x140635e27: imul rdx, qword ptr [rbp - 0x10]
    rdx = v8579;

    // 0x140635e2c: sub rdi, rdx
    rdi = t385;

    // 0x140635e39: add rsi, rdi
    rsi = t386;

    // 0x140635e3c: imul rsi, r8
    rsi = t387;

    // 0x140635e40: sub rdi, rsi
    rdi = t388;

    // 0x140635e43: mov r8, rdi
    r8 = v8613;

    // 0x140635e50: add rdi, r8
    rdi = t389;

    // 0x140635e53: imul rdi, qword ptr [rbp - 0x70]
    rdi = t390;

    // 0x140635e5f: add rax, rcx
    rax = t391;

    // 0x140635e62: add rax, rdx
    rax = t392;

    // 0x140635e65: add rax, rsi
    rax = t393;

    // 0x140635e68: add rax, rdi
    rax = t394;

    // 0x140635e75: add rcx, rax
    rcx = t395;

    // 0x140635e78: add rcx, rbx
    rcx = t396;

    // 0x140635e82: pop rbp
    rbp = v2057;

    // 0x140413b43: mov rsp, r12
    rsp = v8299;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8177;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8190;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8203;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7378;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8227;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7598;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7624;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7678;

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
    rbx = v8273;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8286;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8447;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v8727;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v8777;

    // 0x14001ac30: mov rdi, rcx
    rdi = v8721;

    // 0x14001ac3d: imul rdx, rax
    rdx = t397;

    // 0x14001ac41: mov r15, rdx
    r15 = v8994;

    // 0x14001ac44: shr r15, 0x20
    r15 = t398;

    // 0x14001ac48: mov rcx, rdx
    rcx = v8994;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t399;

    // 0x14001ac4f: shr r15, cl
    r15 = t400;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t401;

    // 0x14001ac5f: imul r15, rax
    r15 = t402;

    // 0x14001ac63: xor r15, rbx
    r15 = t403;

    // 0x14001ac70: imul rax, r15
    rax = t404;

    // 0x14001ac7e: xor r8, rax
    r8 = t405;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v9065;

    // 0x14027c200: mov rax, rcx
    rax = v9067;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t406;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t407;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t408;
    *(uint8_t*)0x7fff001fee4e = t409;
    *(uint8_t*)0x7fff001fee4d = t410;
    *(uint8_t*)0x7fff001fee4c = t411;
    *(uint8_t*)0x7fff001fee4b = t412;
    *(uint8_t*)0x7fff001fee4a = t413;
    *(uint8_t*)0x7fff001fee49 = t414;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t415;
    *(uint8_t*)0x7fff001fee76 = t416;
    *(uint8_t*)0x7fff001fee75 = t417;
    *(uint8_t*)0x7fff001fee74 = t418;
    *(uint8_t*)0x7fff001fee73 = t419;
    *(uint8_t*)0x7fff001fee72 = t420;
    *(uint8_t*)0x7fff001fee71 = t421;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t422;
    *(uint8_t*)0x7fff001fee96 = t423;
    *(uint8_t*)0x7fff001fee95 = t424;
    *(uint8_t*)0x7fff001fee94 = t425;
    *(uint8_t*)0x7fff001fee93 = t426;
    *(uint8_t*)0x7fff001fee92 = t427;
    *(uint8_t*)0x7fff001fee91 = t428;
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
    *(uint8_t*)0x7fff001feecf = t429;
    *(uint8_t*)0x7fff001feece = t430;
    *(uint8_t*)0x7fff001feecd = t431;
    *(uint8_t*)0x7fff001feecc = t432;
    *(uint8_t*)0x7fff001feecb = t433;
    *(uint8_t*)0x7fff001feeca = t434;
    *(uint8_t*)0x7fff001feec9 = t435;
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
    *(uint8_t*)0x7fff001fee27 = t436;
    *(uint8_t*)0x7fff001fee26 = t437;
    *(uint8_t*)0x7fff001fee25 = t438;
    *(uint8_t*)0x7fff001fee24 = t439;
    *(uint8_t*)0x7fff001fee23 = t440;
    *(uint8_t*)0x7fff001fee22 = t441;
    *(uint8_t*)0x7fff001fee21 = t442;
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
    *(uint8_t*)0x7fff001fef2f = t443;
    *(uint8_t*)0x7fff001fef2e = t444;
    *(uint8_t*)0x7fff001fef2d = t445;
    *(uint8_t*)0x7fff001fef2c = t446;
    *(uint8_t*)0x7fff001fef2b = t447;
    *(uint8_t*)0x7fff001fef2a = t448;
    *(uint8_t*)0x7fff001fef29 = t449;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t450;
    *(uint8_t*)0x7fff001fef3e = t451;
    *(uint8_t*)0x7fff001fef3d = t452;
    *(uint8_t*)0x7fff001fef3c = t453;
    *(uint8_t*)0x7fff001fef3b = t454;
    *(uint8_t*)0x7fff001fef3a = t455;
    *(uint8_t*)0x7fff001fef39 = t456;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t457;
    *(uint8_t*)0x7fff001fef46 = t458;
    *(uint8_t*)0x7fff001fef45 = t459;
    *(uint8_t*)0x7fff001fef44 = t460;
    *(uint8_t*)0x7fff001fef43 = t461;
    *(uint8_t*)0x7fff001fef42 = t462;
    *(uint8_t*)0x7fff001fef41 = t463;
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
    *(uint8_t*)0x7fff001fef67 = t464;
    *(uint8_t*)0x7fff001fef66 = t465;
    *(uint8_t*)0x7fff001fef65 = t466;
    *(uint8_t*)0x7fff001fef64 = t467;
    *(uint8_t*)0x7fff001fef63 = t468;
    *(uint8_t*)0x7fff001fef62 = t469;
    *(uint8_t*)0x7fff001fef61 = t470;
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
    *(uint8_t*)0x7fff001fef97 = t471;
    *(uint8_t*)0x7fff001fef96 = t472;
    *(uint8_t*)0x7fff001fef95 = t473;
    *(uint8_t*)0x7fff001fef94 = t474;
    *(uint8_t*)0x7fff001fef93 = t475;
    *(uint8_t*)0x7fff001fef92 = t476;
    *(uint8_t*)0x7fff001fef91 = t477;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t478;
    *(uint8_t*)0x7fff001fef9e = t479;
    *(uint8_t*)0x7fff001fef9d = t480;
    *(uint8_t*)0x7fff001fef9c = t481;
    *(uint8_t*)0x7fff001fef9b = t482;
    *(uint8_t*)0x7fff001fef9a = t483;
    *(uint8_t*)0x7fff001fef99 = t484;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t485;
    *(uint8_t*)0x7fff001fefb6 = t486;
    *(uint8_t*)0x7fff001fefb5 = t487;
    *(uint8_t*)0x7fff001fefb4 = t488;
    *(uint8_t*)0x7fff001fefb3 = t489;
    *(uint8_t*)0x7fff001fefb2 = t490;
    *(uint8_t*)0x7fff001fefb1 = t491;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140437a15: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418503b0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418503be: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1418503d3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140634b67: push rbp
    *(uint8_t*)0x7fff001fee37 = t464;
    *(uint8_t*)0x7fff001fee36 = t465;
    *(uint8_t*)0x7fff001fee35 = t466;
    *(uint8_t*)0x7fff001fee34 = t467;
    *(uint8_t*)0x7fff001fee33 = t468;
    *(uint8_t*)0x7fff001fee32 = t469;
    *(uint8_t*)0x7fff001fee31 = t470;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140634b76: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x66;
    *(uint8_t*)0x7fff001fed7e = 0x42;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0x91;
    *(uint8_t*)0x7fff001fed7b = 0xaf;
    *(uint8_t*)0x7fff001fed7a = 0x99;
    *(uint8_t*)0x7fff001fed79 = 0xdd;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x140634ba6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6542e83f0ca05b61;

    // 0x140634bac: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2848;

    // 0x140634bbd: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6542e83f0ca05b62;

    // 0x140634bd0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x91474242351a86ce;

    // 0x140634bd6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2897;

    // 0x140634be6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x91474242351a86cd;

    // 0x140634bef: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2927;

    // 0x140634c22: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t492;
    *(uint8_t*)0x7fff001fee0e = t493;
    *(uint8_t*)0x7fff001fee0d = t494;
    *(uint8_t*)0x7fff001fee0c = t495;
    *(uint8_t*)0x7fff001fee0b = t496;
    *(uint8_t*)0x7fff001fee0a = t497;
    *(uint8_t*)0x7fff001fee09 = t498;
    *(uint64_t*)0x7fff001fee08 = v2999;

    // 0x140634c34: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t499;
    *(uint8_t*)0x7fff001fed96 = t500;
    *(uint8_t*)0x7fff001fed95 = t501;
    *(uint8_t*)0x7fff001fed94 = t502;
    *(uint8_t*)0x7fff001fed93 = t503;
    *(uint8_t*)0x7fff001fed92 = t504;
    *(uint8_t*)0x7fff001fed91 = t505;
    *(uint64_t*)0x7fff001fed90 = v3014;

    // 0x140634c45: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t506;
    *(uint8_t*)0x7fff001fee06 = t507;
    *(uint8_t*)0x7fff001fee05 = t508;
    *(uint8_t*)0x7fff001fee04 = t509;
    *(uint8_t*)0x7fff001fee03 = t510;
    *(uint8_t*)0x7fff001fee02 = t511;
    *(uint8_t*)0x7fff001fee01 = t512;
    *(uint64_t*)0x7fff001fee00 = v3029;

    // 0x140634c51: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t513;
    *(uint8_t*)0x7fff001fedb6 = t514;
    *(uint8_t*)0x7fff001fedb5 = t515;
    *(uint8_t*)0x7fff001fedb4 = t516;
    *(uint8_t*)0x7fff001fedb3 = t517;
    *(uint8_t*)0x7fff001fedb2 = t518;
    *(uint8_t*)0x7fff001fedb1 = t519;
    *(uint64_t*)0x7fff001fedb0 = v3042;

    // 0x140634c5d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3055;

    // 0x140634c6c: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t520;
    *(uint8_t*)0x7fff001fecfe = t521;
    *(uint8_t*)0x7fff001fecfd = t522;
    *(uint8_t*)0x7fff001fecfc = t523;
    *(uint8_t*)0x7fff001fecfb = t524;
    *(uint8_t*)0x7fff001fecfa = t525;
    *(uint8_t*)0x7fff001fecf9 = t526;
    *(uint64_t*)0x7fff001fecf8 = v3068;

    // 0x140634c7b: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3081;

    // 0x140634c8a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t527;
    *(uint8_t*)0x7fff001fede6 = t528;
    *(uint8_t*)0x7fff001fede5 = t529;
    *(uint8_t*)0x7fff001fede4 = t530;
    *(uint8_t*)0x7fff001fede3 = t531;
    *(uint8_t*)0x7fff001fede2 = t532;
    *(uint8_t*)0x7fff001fede1 = t533;
    *(uint64_t*)0x7fff001fede0 = v3094;

    // 0x140634c96: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t534;
    *(uint8_t*)0x7fff001fecee = t535;
    *(uint8_t*)0x7fff001feced = t536;
    *(uint8_t*)0x7fff001fecec = t537;
    *(uint8_t*)0x7fff001feceb = t538;
    *(uint8_t*)0x7fff001fecea = t539;
    *(uint8_t*)0x7fff001fece9 = t540;
    *(uint64_t*)0x7fff001fece8 = v3107;

    // 0x140634ca5: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t541;
    *(uint8_t*)0x7fff001fee2e = t542;
    *(uint8_t*)0x7fff001fee2d = t543;
    *(uint8_t*)0x7fff001fee2c = t544;
    *(uint8_t*)0x7fff001fee2b = t545;
    *(uint8_t*)0x7fff001fee2a = t546;
    *(uint8_t*)0x7fff001fee29 = t547;
    *(uint64_t*)0x7fff001fee28 = v3120;

    // 0x140634cb1: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t548;
    *(uint8_t*)0x7fff001fedd6 = t549;
    *(uint8_t*)0x7fff001fedd5 = t550;
    *(uint8_t*)0x7fff001fedd4 = t551;
    *(uint8_t*)0x7fff001fedd3 = t552;
    *(uint8_t*)0x7fff001fedd2 = t553;
    *(uint8_t*)0x7fff001fedd1 = t554;
    *(uint64_t*)0x7fff001fedd0 = v3133;

    // 0x140634cbd: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t555;
    *(uint8_t*)0x7fff001fedfe = t556;
    *(uint8_t*)0x7fff001fedfd = t557;
    *(uint8_t*)0x7fff001fedfc = t558;
    *(uint8_t*)0x7fff001fedfb = t559;
    *(uint8_t*)0x7fff001fedfa = t560;
    *(uint8_t*)0x7fff001fedf9 = t561;
    *(uint64_t*)0x7fff001fedf8 = v3146;

    // 0x140634cc9: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t562;
    *(uint8_t*)0x7fff001fedce = t563;
    *(uint8_t*)0x7fff001fedcd = t564;
    *(uint8_t*)0x7fff001fedcc = t565;
    *(uint8_t*)0x7fff001fedcb = t566;
    *(uint8_t*)0x7fff001fedca = t567;
    *(uint8_t*)0x7fff001fedc9 = t568;
    *(uint64_t*)0x7fff001fedc8 = v3159;

    // 0x140634cd5: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0xed;
    *(uint8_t*)0x7fff001fece6 = 0x62;
    *(uint8_t*)0x7fff001fece5 = 0x53;
    *(uint8_t*)0x7fff001fece4 = 0x73;
    *(uint8_t*)0x7fff001fece3 = 0xd8;
    *(uint8_t*)0x7fff001fece2 = 0xd6;
    *(uint8_t*)0x7fff001fece1 = 0xc7;
    *(uint64_t*)0x7fff001fece0 = v3172;

    // 0x140634ce6: mov qword ptr [rbx + r11], r14
    *(uint8_t*)0x7fff001feda7 = t534;
    *(uint8_t*)0x7fff001feda6 = t535;
    *(uint8_t*)0x7fff001feda5 = t536;
    *(uint8_t*)0x7fff001feda4 = t537;
    *(uint8_t*)0x7fff001feda3 = t538;
    *(uint8_t*)0x7fff001feda2 = t539;
    *(uint8_t*)0x7fff001feda1 = t540;
    *(uint64_t*)0x7fff001feda0 = v3107;

    // 0x140634d1e: mov qword ptr [rbx + r11], rdx
    *(uint8_t*)0x7fff001feda7 = t506;
    *(uint8_t*)0x7fff001feda6 = t507;
    *(uint8_t*)0x7fff001feda5 = t508;
    *(uint8_t*)0x7fff001feda4 = t509;
    *(uint8_t*)0x7fff001feda3 = t510;
    *(uint8_t*)0x7fff001feda2 = t511;
    *(uint8_t*)0x7fff001feda1 = t512;
    *(uint64_t*)0x7fff001feda0 = v3029;

    // 0x140634d56: mov qword ptr [rbx + r11], rax
    *(uint8_t*)0x7fff001feda7 = t527;
    *(uint8_t*)0x7fff001feda6 = t528;
    *(uint8_t*)0x7fff001feda5 = t529;
    *(uint8_t*)0x7fff001feda4 = t530;
    *(uint8_t*)0x7fff001feda3 = t531;
    *(uint8_t*)0x7fff001feda2 = t532;
    *(uint8_t*)0x7fff001feda1 = t533;
    *(uint64_t*)0x7fff001feda0 = v3094;

    // 0x140634d8e: mov qword ptr [rbx + r11], r10
    *(uint64_t*)0x7fff001feda0 = v3027;

    // 0x140634dc6: mov qword ptr [r11 + r10], rsi
    *(uint8_t*)0x7fff001feda7 = t513;
    *(uint8_t*)0x7fff001feda6 = t514;
    *(uint8_t*)0x7fff001feda5 = t515;
    *(uint8_t*)0x7fff001feda4 = t516;
    *(uint8_t*)0x7fff001feda3 = t517;
    *(uint8_t*)0x7fff001feda2 = t518;
    *(uint8_t*)0x7fff001feda1 = t519;
    *(uint64_t*)0x7fff001feda0 = v3042;

    // 0x140634dfe: mov qword ptr [r11 + r10], r15
    *(uint8_t*)0x7fff001feda7 = t555;
    *(uint8_t*)0x7fff001feda6 = t556;
    *(uint8_t*)0x7fff001feda5 = t557;
    *(uint8_t*)0x7fff001feda4 = t558;
    *(uint8_t*)0x7fff001feda3 = t559;
    *(uint8_t*)0x7fff001feda2 = t560;
    *(uint8_t*)0x7fff001feda1 = t561;
    *(uint64_t*)0x7fff001feda0 = v3146;

    // 0x140634e3a: mov qword ptr [r11 + r10], rax
    *(uint8_t*)0x7fff001feda7 = t569;
    *(uint8_t*)0x7fff001feda6 = t570;
    *(uint8_t*)0x7fff001feda5 = t571;
    *(uint8_t*)0x7fff001feda4 = t572;
    *(uint8_t*)0x7fff001feda3 = t573;
    *(uint8_t*)0x7fff001feda2 = t574;
    *(uint8_t*)0x7fff001feda1 = t575;
    *(uint64_t*)0x7fff001feda0 = v3559;

    // 0x140634e76: mov qword ptr [r10 + rax], r15
    *(uint8_t*)0x7fff001feda7 = t576;
    *(uint8_t*)0x7fff001feda6 = t577;
    *(uint8_t*)0x7fff001feda5 = t578;
    *(uint8_t*)0x7fff001feda4 = t579;
    *(uint8_t*)0x7fff001feda3 = t580;
    *(uint8_t*)0x7fff001feda2 = t581;
    *(uint8_t*)0x7fff001feda1 = t582;
    *(uint64_t*)0x7fff001feda0 = v3623;

    // 0x140634eae: movups xmmword ptr [r10 + rax], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x140634eeb: mov qword ptr [r10 + rax], rdx
    *(uint8_t*)0x7fff001feda7 = t583;
    *(uint8_t*)0x7fff001feda6 = t584;
    *(uint8_t*)0x7fff001feda5 = t585;
    *(uint8_t*)0x7fff001feda4 = t586;
    *(uint8_t*)0x7fff001feda3 = t587;
    *(uint8_t*)0x7fff001feda2 = t588;
    *(uint8_t*)0x7fff001feda1 = t589;
    *(uint64_t*)0x7fff001feda0 = v3757;

    // 0x140634f3e: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x7865b6e9ded5a00;

    // 0x140634f64: sub r14d, eax
    *(bytes<0>*)<sym> = t590;

    // 0x140634f67: add r14d, 0x2b5cf6de
    *(bytes<0>*)<sym> = t591;

    // 0x140634f72: add r14d, eax
    *(bytes<0>*)<sym> = t592;

    // 0x140634f75: mov dword ptr [r11 + rbx], r14d
    *(uint8_t*)0x7fff001feda3 = t593;
    *(uint8_t*)0x7fff001feda2 = t594;
    *(uint8_t*)0x7fff001feda1 = t595;
    *(uint32_t*)0x7fff001feda0 = v3919;

    // 0x140634fb1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = v3760;
    *(uint8_t*)0x7fff001fedee = v3761;
    *(uint8_t*)0x7fff001feded = v3762;
    *(uint8_t*)0x7fff001fedec = v3763;
    *(uint8_t*)0x7fff001fedeb = v3929;
    *(uint8_t*)0x7fff001fedea = v3930;
    *(uint8_t*)0x7fff001fede9 = v3931;
    *(uint64_t*)0x7fff001fede8 = v3986;

    // 0x140634fed: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = v3760;
    *(uint8_t*)0x7fff001fed06 = v3761;
    *(uint8_t*)0x7fff001fed05 = v3762;
    *(uint8_t*)0x7fff001fed04 = v3763;
    *(uint8_t*)0x7fff001fed03 = v3929;
    *(uint8_t*)0x7fff001fed02 = v3930;
    *(uint8_t*)0x7fff001fed01 = v3931;
    *(uint64_t*)0x7fff001fed00 = v4050;

    // 0x140635030: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001feda7 = t596;
    *(uint8_t*)0x7fff001feda6 = t597;
    *(uint8_t*)0x7fff001feda5 = t598;
    *(uint8_t*)0x7fff001feda4 = t599;
    *(uint8_t*)0x7fff001feda3 = t600;
    *(uint8_t*)0x7fff001feda2 = t601;
    *(uint8_t*)0x7fff001feda1 = t602;
    *(uint64_t*)0x7fff001feda0 = v4121;

    // 0x1406350c5: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3862;

    // 0x1406350cd: mov qword ptr [rcx + r8], r11
    *(uint8_t*)0x7fff001feda7 = t603;
    *(uint8_t*)0x7fff001feda6 = t604;
    *(uint8_t*)0x7fff001feda5 = t605;
    *(uint8_t*)0x7fff001feda4 = t606;
    *(uint8_t*)0x7fff001feda3 = t607;
    *(uint8_t*)0x7fff001feda2 = t608;
    *(uint8_t*)0x7fff001feda1 = t609;
    *(uint64_t*)0x7fff001feda0 = v4251;

    // 0x140635144: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x14063514e: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xfa;
    *(uint8_t*)0x7fff001fed2e = 0x97;
    *(uint8_t*)0x7fff001fed2d = 0x8a;
    *(uint8_t*)0x7fff001fed2c = 0x5b;
    *(uint8_t*)0x7fff001fed2b = 0x77;
    *(uint8_t*)0x7fff001fed2a = 0x95;
    *(uint8_t*)0x7fff001fed29 = 0x32;
    *(uint64_t*)0x7fff001fed28 = v4427;

    // 0x14063516a: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0xf1;
    *(uint8_t*)0x7fff001fed26 = 0x9b;
    *(uint8_t*)0x7fff001fed25 = 0x1c;
    *(uint8_t*)0x7fff001fed24 = 0xa0;
    *(uint8_t*)0x7fff001fed23 = 0x86;
    *(uint8_t*)0x7fff001fed22 = 0xbc;
    *(uint8_t*)0x7fff001fed21 = 0xa1;
    *(uint64_t*)0x7fff001fed20 = v4468;

    // 0x14063518d: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x53;
    *(uint8_t*)0x7fff001fed1e = 0x35;
    *(uint8_t*)0x7fff001fed1d = 0xf7;
    *(uint8_t*)0x7fff001fed1c = 0x77;
    *(uint8_t*)0x7fff001fed1b = 0xb8;
    *(uint8_t*)0x7fff001fed1a = 0x66;
    *(uint8_t*)0x7fff001fed19 = 0x57;
    *(uint64_t*)0x7fff001fed18 = v4521;

    // 0x1406351a8: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xac;
    *(uint8_t*)0x7fff001fed16 = 0xca;
    *(uint8_t*)0x7fff001fed15 = 0x8;
    *(uint8_t*)0x7fff001fed14 = 0x88;
    *(uint8_t*)0x7fff001fed13 = 0x49;
    *(uint8_t*)0x7fff001fed12 = 0x8e;
    *(uint8_t*)0x7fff001fed11 = 0xd7;
    *(uint64_t*)0x7fff001fed10 = v4548;

    // 0x1406351b2: mov qword ptr [r8 + r11], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x1;
    *(uint8_t*)0x7fff001feda2 = 0xf5;
    *(uint8_t*)0x7fff001feda1 = 0x2f;
    *(uint64_t*)0x7fff001feda0 = v4567;

    // 0x140635210: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2878;

    // 0x14063521b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4702;

    // 0x14063529a: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x1406353d3: cmp r13, rax
    *(bytes<0>*)<sym> = t610;

    // 0x1406353da: and r11d, r14d
    *(bytes<0>*)<sym> = t611;

    // 0x1406354e5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5513;

    // 0x140635522: mov qword ptr [r8 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v4899;

    // 0x140635526: and edi, r13d
    *(bytes<0>*)<sym> = t612;

    // 0x140635529: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t613;
    *(uint8_t*)0x7fff001fee16 = t614;
    *(uint8_t*)0x7fff001fee15 = t615;
    *(uint8_t*)0x7fff001fee14 = t616;
    *(uint8_t*)0x7fff001fee13 = t617;
    *(uint8_t*)0x7fff001fee12 = t618;
    *(uint8_t*)0x7fff001fee11 = t619;
    *(uint64_t*)0x7fff001fee10 = v5600;

    // 0x140635537: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t620;
    *(uint8_t*)0x7fff001fed36 = t621;
    *(uint8_t*)0x7fff001fed35 = t622;
    *(uint8_t*)0x7fff001fed34 = t623;
    *(uint8_t*)0x7fff001fed33 = t624;
    *(uint8_t*)0x7fff001fed32 = t625;
    *(uint8_t*)0x7fff001fed31 = t626;
    *(uint64_t*)0x7fff001fed30 = v5629;

    // 0x14063565f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5971;

    // 0x140635674: and r15d, r11d
    *(bytes<0>*)<sym> = t627;

    // 0x1406356a3: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t628;
    *(uint8_t*)0x7fff001fed3e = t629;
    *(uint8_t*)0x7fff001fed3d = t630;
    *(uint8_t*)0x7fff001fed3c = t631;
    *(uint8_t*)0x7fff001fed3b = t632;
    *(uint8_t*)0x7fff001fed3a = t633;
    *(uint8_t*)0x7fff001fed39 = t634;
    *(uint64_t*)0x7fff001fed38 = v6056;

    // 0x1406357a7: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t635;
    *(uint8_t*)0x7fff001fed9e = t636;
    *(uint8_t*)0x7fff001fed9d = t637;
    *(uint8_t*)0x7fff001fed9c = t638;
    *(uint8_t*)0x7fff001fed9b = t639;
    *(uint8_t*)0x7fff001fed9a = t640;
    *(uint8_t*)0x7fff001fed99 = t641;
    *(uint64_t*)0x7fff001fed98 = v6000;

    // 0x1406357d3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6409;

    // 0x1406357e8: and r15d, r14d
    *(bytes<0>*)<sym> = t642;

    // 0x140635854: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t643;
    *(uint8_t*)0x7fff001fed46 = t644;
    *(uint8_t*)0x7fff001fed45 = t645;
    *(uint8_t*)0x7fff001fed44 = t646;
    *(uint8_t*)0x7fff001fed43 = t647;
    *(uint8_t*)0x7fff001fed42 = t648;
    *(uint8_t*)0x7fff001fed41 = t649;
    *(uint64_t*)0x7fff001fed40 = v6577;

    // 0x140635874: cmp rcx, 4
    *(bytes<0>*)<sym> = t650;

    // 0x140635878: adc ebx, 0
    *(bytes<0>*)<sym> = t651;

    // 0x140635894: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6663;

    // 0x1406358a6: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t652;
    *(uint8_t*)0x7fff001fee2e = t653;
    *(uint8_t*)0x7fff001fee2d = t654;
    *(uint8_t*)0x7fff001fee2c = t655;
    *(uint8_t*)0x7fff001fee2b = t617;
    *(uint8_t*)0x7fff001fee2a = t618;
    *(uint8_t*)0x7fff001fee29 = t619;
    *(uint64_t*)0x7fff001fee28 = v6692;

    // 0x1406358b5: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t656;
    *(uint8_t*)0x7fff001fed4e = t657;
    *(uint8_t*)0x7fff001fed4d = t658;
    *(uint8_t*)0x7fff001fed4c = t659;
    *(uint8_t*)0x7fff001fed4b = t660;
    *(uint8_t*)0x7fff001fed4a = t661;
    *(uint8_t*)0x7fff001fed49 = t662;
    *(uint64_t*)0x7fff001fed48 = v6640;

    // 0x140635929: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t663;
    *(uint8_t*)0x7fff001fee0e = t664;
    *(uint8_t*)0x7fff001fee0d = t665;
    *(uint8_t*)0x7fff001fee0c = t666;
    *(uint8_t*)0x7fff001fee0b = t667;
    *(uint8_t*)0x7fff001fee0a = t668;
    *(uint8_t*)0x7fff001fee09 = t669;
    *(uint64_t*)0x7fff001fee08 = v6880;

    // 0x140635961: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x8c;
    *(uint8_t*)0x7fff001fed66 = 0xb5;
    *(uint8_t*)0x7fff001fed65 = 0x1b;
    *(uint8_t*)0x7fff001fed64 = 0x14;
    *(uint8_t*)0x7fff001fed63 = 0x59;
    *(uint8_t*)0x7fff001fed62 = 0x22;
    *(uint8_t*)0x7fff001fed61 = 0xcb;
    *(uint64_t*)0x7fff001fed60 = v6929;

    // 0x140635975: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x84;
    *(uint8_t*)0x7fff001fedf6 = 0x3a;
    *(uint8_t*)0x7fff001fedf5 = 0x1;
    *(uint8_t*)0x7fff001fedf4 = 0xa1;
    *(uint8_t*)0x7fff001fedf3 = 0x28;
    *(uint8_t*)0x7fff001fedf2 = 0x90;
    *(uint8_t*)0x7fff001fedf1 = 0x50;
    *(uint64_t*)0x7fff001fedf0 = v6949;

    // 0x140635986: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xa1;
    *(uint8_t*)0x7fff001fed6e = 0x64;
    *(uint8_t*)0x7fff001fed6d = 0x48;
    *(uint8_t*)0x7fff001fed6c = 0x75;
    *(uint8_t*)0x7fff001fed6b = 0x97;
    *(uint8_t*)0x7fff001fed6a = 0xb0;
    *(uint8_t*)0x7fff001fed69 = 0x9c;
    *(uint64_t*)0x7fff001fed68 = v6969;

    // 0x14063599a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xc2;
    *(uint8_t*)0x7fff001fed76 = 0x4c;
    *(uint8_t*)0x7fff001fed75 = 0xf1;
    *(uint8_t*)0x7fff001fed74 = 0x2e;
    *(uint8_t*)0x7fff001fed73 = 0xd8;
    *(uint8_t*)0x7fff001fed72 = 0x2d;
    *(uint8_t*)0x7fff001fed71 = 0x8d;
    *(uint64_t*)0x7fff001fed70 = v6989;

    // 0x140635a28: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t670;
    *(uint8_t*)0x7fff001fed5e = t671;
    *(uint8_t*)0x7fff001fed5d = t672;
    *(uint8_t*)0x7fff001fed5c = t673;
    *(uint8_t*)0x7fff001fed5b = t674;
    *(uint8_t*)0x7fff001fed5a = t675;
    *(uint8_t*)0x7fff001fed59 = t676;
    *(uint64_t*)0x7fff001fed58 = v7190;

    // 0x140635a40: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t677;
    *(uint8_t*)0x7fff001fed56 = t678;
    *(uint8_t*)0x7fff001fed55 = t679;
    *(uint8_t*)0x7fff001fed54 = t680;
    *(uint8_t*)0x7fff001fed53 = t681;
    *(uint8_t*)0x7fff001fed52 = t682;
    *(uint8_t*)0x7fff001fed51 = t683;
    *(uint64_t*)0x7fff001fed50 = v6571;

    // 0x140635a6d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t684;
    *(uint8_t*)0x7fff001fee06 = t685;
    *(uint8_t*)0x7fff001fee05 = t686;
    *(uint8_t*)0x7fff001fee04 = t687;
    *(uint8_t*)0x7fff001fee03 = t688;
    *(uint8_t*)0x7fff001fee02 = t689;
    *(uint8_t*)0x7fff001fee01 = t690;
    *(uint64_t*)0x7fff001fee00 = v7295;

    // 0x140635acf: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t691;
    *(uint8_t*)0x7fff001fedd6 = t692;
    *(uint8_t*)0x7fff001fedd5 = t693;
    *(uint8_t*)0x7fff001fedd4 = t694;
    *(uint8_t*)0x7fff001fedd3 = t695;
    *(uint8_t*)0x7fff001fedd2 = t696;
    *(uint8_t*)0x7fff001fedd1 = t697;
    *(uint64_t*)0x7fff001fedd0 = v7428;

    // 0x140635ae9: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t698;
    *(uint8_t*)0x7fff001fedbe = t699;
    *(uint8_t*)0x7fff001fedbd = t700;
    *(uint8_t*)0x7fff001fedbc = t701;
    *(uint8_t*)0x7fff001fedbb = t702;
    *(uint8_t*)0x7fff001fedba = t703;
    *(uint8_t*)0x7fff001fedb9 = t704;
    *(uint64_t*)0x7fff001fedb8 = v7477;

    // 0x140635b2b: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t705;
    *(uint8_t*)0x7fff001fedc6 = t706;
    *(uint8_t*)0x7fff001fedc5 = t707;
    *(uint8_t*)0x7fff001fedc4 = t708;
    *(uint8_t*)0x7fff001fedc3 = t709;
    *(uint8_t*)0x7fff001fedc2 = t710;
    *(uint8_t*)0x7fff001fedc1 = t711;
    *(uint64_t*)0x7fff001fedc0 = v7282;

    // 0x140635ba1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t712;
    *(uint8_t*)0x7fff001fedfe = t713;
    *(uint8_t*)0x7fff001fedfd = t714;
    *(uint8_t*)0x7fff001fedfc = t715;
    *(uint8_t*)0x7fff001fedfb = t716;
    *(uint8_t*)0x7fff001fedfa = t717;
    *(uint8_t*)0x7fff001fedf9 = t718;
    *(uint64_t*)0x7fff001fedf8 = v7702;

    // 0x140635bc7: mov r9d, edx
    *(bytes<0>*)<sym> = t719;

    // 0x140635bde: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xad;
    *(uint8_t*)0x7fff001fedee = 0x37;
    *(uint8_t*)0x7fff001feded = 0x87;
    *(uint8_t*)0x7fff001fedec = 0x77;
    *(uint8_t*)0x7fff001fedeb = 0x6a;
    *(uint8_t*)0x7fff001fedea = 0x90;
    *(uint8_t*)0x7fff001fede9 = 0xd7;
    *(uint64_t*)0x7fff001fede8 = v7760;

    // 0x140635bf0: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t720;
    *(uint8_t*)0x7fff001fee2e = t721;
    *(uint8_t*)0x7fff001fee2d = t722;
    *(uint8_t*)0x7fff001fee2c = t723;
    *(uint8_t*)0x7fff001fee2b = t724;
    *(uint8_t*)0x7fff001fee2a = t725;
    *(uint8_t*)0x7fff001fee29 = t726;
    *(uint64_t*)0x7fff001fee28 = v7791;

    // 0x140635c02: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t727;
    *(uint8_t*)0x7fff001fedde = t728;
    *(uint8_t*)0x7fff001feddd = t729;
    *(uint8_t*)0x7fff001feddc = t730;
    *(uint8_t*)0x7fff001feddb = t731;
    *(uint8_t*)0x7fff001fedda = t732;
    *(uint8_t*)0x7fff001fedd9 = t733;
    *(uint64_t*)0x7fff001fedd8 = v7826;

    // 0x140635c09: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t734;
    *(uint8_t*)0x7fff001fedce = t735;
    *(uint8_t*)0x7fff001fedcd = t736;
    *(uint8_t*)0x7fff001fedcc = t737;
    *(uint8_t*)0x7fff001fedcb = t738;
    *(uint8_t*)0x7fff001fedca = t739;
    *(uint8_t*)0x7fff001fedc9 = t740;
    *(uint64_t*)0x7fff001fedc8 = v7839;

    // 0x140635c11: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t741;
    *(uint8_t*)0x7fff001fede6 = t742;
    *(uint8_t*)0x7fff001fede5 = t743;
    *(uint8_t*)0x7fff001fede4 = t744;
    *(uint8_t*)0x7fff001fede3 = t745;
    *(uint8_t*)0x7fff001fede2 = t746;
    *(uint8_t*)0x7fff001fede1 = t747;
    *(uint64_t*)0x7fff001fede0 = v7858;

    // 0x140635c1f: mov ebx, r15d
    *(bytes<0>*)<sym> = t748;

    // 0x140635c22: and ebx, r8d
    *(bytes<0>*)<sym> = t749;

    // 0x140635c25: mov eax, r15d
    *(bytes<0>*)<sym> = t748;

    // 0x140635c28: and eax, 0x103d440
    *(bytes<0>*)<sym> = t750;

    // 0x140635c2d: add eax, eax
    *(bytes<0>*)<sym> = t751;

    // 0x140635c2f: lea edx, [r15 + 0x503d440]
    *(bytes<0>*)<sym> = t752;

    // 0x140635c36: and edx, r8d
    *(bytes<0>*)<sym> = t753;

    // 0x140635c39: neg eax
    *(bytes<0>*)<sym> = t754;

    // 0x140635c3b: lea r14d, [r15 + rax]
    *(bytes<0>*)<sym> = t755;

    // 0x140635c3f: add r14d, 0x503d440
    *(bytes<0>*)<sym> = t756;

    // 0x140635c46: and r14d, r8d
    *(bytes<0>*)<sym> = t757;

    // 0x140635c50: mov r13d, eax
    *(bytes<0>*)<sym> = t758;

    // 0x140635c53: and r13d, r8d
    *(bytes<0>*)<sym> = t759;

    // 0x140635c5d: and ecx, 0x14a64e5
    *(bytes<0>*)<sym> = t760;

    // 0x140635c65: cmp r14d, edx
    *(bytes<0>*)<sym> = t761;

    // 0x140635c6c: cmp edx, ebx
    *(bytes<0>*)<sym> = t762;

    // 0x140635c6e: adc eax, 0xa53272
    *(bytes<0>*)<sym> = t763;

    // 0x140635c75: sub edx, ecx
    *(bytes<0>*)<sym> = t764;

    // 0x140635c77: sub edx, edi
    *(bytes<0>*)<sym> = t765;

    // 0x140635c82: and ebx, r8d
    *(bytes<0>*)<sym> = t766;

    // 0x140635c85: and eax, r8d
    *(bytes<0>*)<sym> = t767;

    // 0x140635c93: and r15d, 0x18c
    *(bytes<0>*)<sym> = t768;

    // 0x140635c9c: add ecx, edi
    *(bytes<0>*)<sym> = t769;

    // 0x140635ca1: and edx, edi
    *(bytes<0>*)<sym> = t770;

    // 0x140635ca5: cmp ebx, eax
    *(bytes<0>*)<sym> = t771;

    // 0x140635caa: or ecx, edx
    *(bytes<0>*)<sym> = t772;

    // 0x140635cac: or ecx, r15d
    *(bytes<0>*)<sym> = t773;

    // 0x140635caf: cmp eax, r13d
    *(bytes<0>*)<sym> = t774;

    // 0x140635cc0: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t775;
    *(uint8_t*)0x7fff001fee46 = t776;
    *(uint8_t*)0x7fff001fee45 = t777;
    *(uint8_t*)0x7fff001fee44 = t778;
    *(uint8_t*)0x7fff001fee43 = t779;
    *(uint8_t*)0x7fff001fee42 = t780;
    *(uint8_t*)0x7fff001fee41 = t781;
    *(uint64_t*)0x7fff001fee40 = v8164;

    // 0x140635cc7: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t782;
    *(uint8_t*)0x7fff001fee4e = t783;
    *(uint8_t*)0x7fff001fee4d = t784;
    *(uint8_t*)0x7fff001fee4c = t785;
    *(uint8_t*)0x7fff001fee4b = t786;
    *(uint8_t*)0x7fff001fee4a = t787;
    *(uint8_t*)0x7fff001fee49 = t788;
    *(uint64_t*)0x7fff001fee48 = v8177;

    // 0x140635cd2: mov qword ptr [rax + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t789;
    *(uint8_t*)0x7fff001fee76 = t790;
    *(uint8_t*)0x7fff001fee75 = t791;
    *(uint8_t*)0x7fff001fee74 = t792;
    *(uint8_t*)0x7fff001fee73 = t793;
    *(uint8_t*)0x7fff001fee72 = t794;
    *(uint8_t*)0x7fff001fee71 = t795;
    *(uint64_t*)0x7fff001fee70 = v8190;

    // 0x140635cda: mov qword ptr [rax + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t796;
    *(uint8_t*)0x7fff001fee96 = t797;
    *(uint8_t*)0x7fff001fee95 = t798;
    *(uint8_t*)0x7fff001fee94 = t799;
    *(uint8_t*)0x7fff001fee93 = t800;
    *(uint8_t*)0x7fff001fee92 = t801;
    *(uint8_t*)0x7fff001fee91 = t802;
    *(uint64_t*)0x7fff001fee90 = v8203;

    // 0x140635cde: mov qword ptr [rax + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t803;
    *(uint8_t*)0x7fff001feece = t804;
    *(uint8_t*)0x7fff001feecd = t805;
    *(uint8_t*)0x7fff001feecc = t806;
    *(uint8_t*)0x7fff001feecb = t807;
    *(uint8_t*)0x7fff001feeca = t808;
    *(uint8_t*)0x7fff001feec9 = t809;
    *(uint64_t*)0x7fff001feec8 = v7378;

    // 0x140635ce9: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t810;
    *(uint8_t*)0x7fff001fef2e = t811;
    *(uint8_t*)0x7fff001fef2d = t812;
    *(uint8_t*)0x7fff001fef2c = t813;
    *(uint8_t*)0x7fff001fef2b = t814;
    *(uint8_t*)0x7fff001fef2a = t815;
    *(uint8_t*)0x7fff001fef29 = t816;
    *(uint64_t*)0x7fff001fef28 = v8227;

    // 0x140635cf0: mov qword ptr [rax + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t817;
    *(uint8_t*)0x7fff001fef36 = t818;
    *(uint8_t*)0x7fff001fef35 = t819;
    *(uint8_t*)0x7fff001fef34 = t820;
    *(uint8_t*)0x7fff001fef33 = t821;
    *(uint8_t*)0x7fff001fef32 = t822;
    *(uint8_t*)0x7fff001fef31 = t823;
    *(uint64_t*)0x7fff001fef30 = v7598;

    // 0x140635cf7: mov qword ptr [rax + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t824;
    *(uint8_t*)0x7fff001fef3e = t825;
    *(uint8_t*)0x7fff001fef3d = t826;
    *(uint8_t*)0x7fff001fef3c = t827;
    *(uint8_t*)0x7fff001fef3b = t828;
    *(uint8_t*)0x7fff001fef3a = t829;
    *(uint8_t*)0x7fff001fef39 = t830;
    *(uint64_t*)0x7fff001fef38 = v7624;

    // 0x140635cfe: mov qword ptr [rax + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t831;
    *(uint8_t*)0x7fff001fef46 = t832;
    *(uint8_t*)0x7fff001fef45 = t833;
    *(uint8_t*)0x7fff001fef44 = t834;
    *(uint8_t*)0x7fff001fef43 = t835;
    *(uint8_t*)0x7fff001fef42 = t836;
    *(uint8_t*)0x7fff001fef41 = t837;
    *(uint64_t*)0x7fff001fef40 = v7678;

    // 0x140635d09: mov qword ptr [rax + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t838;
    *(uint8_t*)0x7fff001fef96 = t839;
    *(uint8_t*)0x7fff001fef95 = t840;
    *(uint8_t*)0x7fff001fef94 = t841;
    *(uint8_t*)0x7fff001fef93 = t842;
    *(uint8_t*)0x7fff001fef92 = t843;
    *(uint8_t*)0x7fff001fef91 = t844;
    *(uint64_t*)0x7fff001fef90 = v8273;

    // 0x140635d14: mov qword ptr [rax + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t845;
    *(uint8_t*)0x7fff001fef9e = t846;
    *(uint8_t*)0x7fff001fef9d = t847;
    *(uint8_t*)0x7fff001fef9c = t848;
    *(uint8_t*)0x7fff001fef9b = t849;
    *(uint8_t*)0x7fff001fef9a = t850;
    *(uint8_t*)0x7fff001fef99 = t851;
    *(uint64_t*)0x7fff001fef98 = v8286;

    // 0x140635d23: sub r8d, ecx
    *(bytes<0>*)<sym> = t852;

    // 0x140635d37: add r8d, 0xc6
    *(bytes<0>*)<sym> = t853;

    // 0x140635d88: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t854;
    *(uint8_t*)0x7fff001fefb6 = t855;
    *(uint8_t*)0x7fff001fefb5 = t856;
    *(uint8_t*)0x7fff001fefb4 = t857;
    *(uint8_t*)0x7fff001fefb3 = t858;
    *(uint8_t*)0x7fff001fefb2 = t859;
    *(uint8_t*)0x7fff001fefb1 = t860;
    *(uint64_t*)0x7fff001fefb0 = v8447;

    // 0x140635dd3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t861;
    *(uint8_t*)0x7fff001fefde = t862;
    *(uint8_t*)0x7fff001fefdd = t863;
    *(uint8_t*)0x7fff001fefdc = t864;
    *(uint8_t*)0x7fff001fefdb = t865;
    *(uint8_t*)0x7fff001fefda = t866;
    *(uint8_t*)0x7fff001fefd9 = t867;
    *(uint64_t*)0x7fff001fefd8 = v8514;

    // 0x140413b46: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x140413b4b;

    // 0x140413b53: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x140413b57;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t868;
    *(uint8_t*)0x7fff001feff6 = t869;
    *(uint8_t*)0x7fff001feff5 = t870;
    *(uint8_t*)0x7fff001feff4 = t871;
    *(uint8_t*)0x7fff001feff3 = t872;
    *(uint8_t*)0x7fff001feff2 = t873;
    *(uint8_t*)0x7fff001feff1 = t874;
    *(uint64_t*)0x7fff001feff0 = v8757;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t875;
    *(uint8_t*)0x7fff001fefee = t876;
    *(uint8_t*)0x7fff001fefed = t877;
    *(uint8_t*)0x7fff001fefec = t878;
    *(uint8_t*)0x7fff001fefeb = t879;
    *(uint8_t*)0x7fff001fefea = t880;
    *(uint8_t*)0x7fff001fefe9 = t881;
    *(uint64_t*)0x7fff001fefe8 = v8733;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t882;
    *(uint8_t*)0x7fff001fefe6 = t883;
    *(uint8_t*)0x7fff001fefe5 = t884;
    *(uint8_t*)0x7fff001fefe4 = t885;
    *(uint8_t*)0x7fff001fefe3 = t886;
    *(uint8_t*)0x7fff001fefe2 = t887;
    *(uint8_t*)0x7fff001fefe1 = t888;
    *(uint64_t*)0x7fff001fefe0 = v8755;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8731;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t889;
    *(uint8_t*)0x7fff001fefd6 = t890;
    *(uint8_t*)0x7fff001fefd5 = t891;
    *(uint8_t*)0x7fff001fefd4 = t892;
    *(uint8_t*)0x7fff001fefd3 = t893;
    *(uint8_t*)0x7fff001fefd2 = t894;
    *(uint8_t*)0x7fff001fefd1 = t895;
    *(uint64_t*)0x7fff001fefd0 = v8741;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t896;
    *(uint8_t*)0x7fff001fefce = t897;
    *(uint8_t*)0x7fff001fefcd = t898;
    *(uint8_t*)0x7fff001fefcc = t899;
    *(uint8_t*)0x7fff001fefcb = t900;
    *(uint8_t*)0x7fff001fefca = t901;
    *(uint8_t*)0x7fff001fefc9 = t902;
    *(uint64_t*)0x7fff001fefc8 = v8773;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t903;
    *(uint8_t*)0x7fff001fefc6 = t904;
    *(uint8_t*)0x7fff001fefc5 = t905;
    *(uint8_t*)0x7fff001fefc4 = t906;
    *(uint8_t*)0x7fff001fefc3 = t907;
    *(uint8_t*)0x7fff001fefc2 = t908;
    *(uint8_t*)0x7fff001fefc1 = t909;
    *(uint64_t*)0x7fff001fefc0 = v8771;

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
    *(uint8_t*)0x7fff001fefa8 = 0x0;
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
    *(bytes<0>*)<sym> = t910;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t911;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t912;
    *(uint8_t*)0x7fff001fee96 = t913;
    *(uint8_t*)0x7fff001fee95 = t914;
    *(uint8_t*)0x7fff001fee94 = t915;
    *(uint8_t*)0x7fff001fee93 = t916;
    *(uint8_t*)0x7fff001fee92 = t917;
    *(uint8_t*)0x7fff001fee91 = t918;
    *(uint64_t*)0x7fff001fee90 = v8990;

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
    *(uint64_t*)0x7fff001fee80 = v9092;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t919;
    *(uint8_t*)0x7fff001fee7e = t920;
    *(uint8_t*)0x7fff001fee7d = t921;
    *(uint8_t*)0x7fff001fee7c = t922;
    *(uint8_t*)0x7fff001fee7b = t923;
    *(uint8_t*)0x7fff001fee7a = t924;
    *(uint8_t*)0x7fff001fee79 = t925;
    *(uint64_t*)0x7fff001fee78 = v9051;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9094;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v9067;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v9088;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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
    *(uint8_t*)0x7fff001fee27 = t926;
    *(uint8_t*)0x7fff001fee26 = t927;
    *(uint8_t*)0x7fff001fee25 = t928;
    *(uint8_t*)0x7fff001fee24 = t929;
    *(uint8_t*)0x7fff001fee23 = t930;
    *(uint8_t*)0x7fff001fee22 = t931;
    *(uint8_t*)0x7fff001fee21 = t932;
    *(uint64_t*)0x7fff001fee20 = v8988;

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
