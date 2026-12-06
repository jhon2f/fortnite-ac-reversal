# Devirtualized pseudocode — chain bdll_1803ec9da

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ec9da` |
| seed | `0xa4861f28a0e3b2da` |
| insns_emulated | `2073` |
| expected_insns | `2012` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803dca30` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1788 |
| raw mem_writes | 2402 |
| stmts after lifting | 4190 |
| constant-only writes before fold | 2613 |
| constant-only writes after fold  | 2613 |
| byte-stores coalesced | 254 |
| stmts killed by DCE | 1758 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0f0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2949 * v2055)
    t2 = (v4005 ^ v4001)
    t3 = (v4007 * v4001)
    t4 = (v4018 >> 0x3c)
    t5 = (v4027 >> 0x20)
    t6 = (v4029 >> (zext<64>(extract<7:0>(v4020)) & 0x3f))
    t7 = (v2805 ^ v4043)
    t8 = (v4045 * v4043)
    t9 = (v4056 >> 0x3c)
   t10 = (v4065 >> 0x20)
   t11 = (v4067 >> (zext<64>(extract<7:0>(v4058)) & 0x3f))
   t12 = (v4036 ^ v4014)
   t13 = (v4081 * v4001)
   t14 = (v4074 ^ v4052)
   t15 = (v4092 * v4043)
   t16 = (v4088 ^ v4099)
   t17 = (v4110 ^ v4103)
   t18 = (v4121 ^ v4119)
   t19 = (v4123 * v4119)
   t20 = (v4134 >> 0x3c)
   t21 = (v4143 >> 0x20)
   t22 = (v4145 >> (zext<64>(extract<7:0>(v4136)) & 0x3f))
   t23 = (v4152 ^ v4130)
   t24 = (v4159 * v4119)
   t25 = (v4166 ^ v4099)
   t26 = (v4177 ^ v4170)
   t27 = (v4188 ^ v4186)
   t28 = (v4201 * v4186)
   t29 = (v4212 >> 0x3c)
   t30 = (v4221 >> 0x20)
   t31 = (v4223 >> (zext<64>(extract<7:0>(v4214)) & 0x3f))
   t32 = (v4179 | v4112)
   t33 = (v4230 ^ v4208)
   t34 = (v4244 * v4186)
   t35 = (v4251 ^ v4099)
   t36 = (v4262 ^ v4255)
   t37 = (v4264 | v4237)
   t38 = concat(0x0, ((v4340 == 1) ? 0x1 : 0x0))
   t39 = (v4003 ^ v4348)
   t40 = (v4350 * v4348)
   t41 = (v4361 >> 0x3c)
   t42 = (v4370 >> 0x20)
   t43 = (v4372 >> (zext<64>(extract<7:0>(v4363)) & 0x3f))
   t44 = (v4379 ^ v4357)
   t45 = (v4386 * v4348)
   t46 = (v4393 ^ v4099)
   t47 = (v4454 + v4446)
   t48 = zext<?>(v4567)
   t49 = zext<?>(v4570)
   t50 = (v4622 >> 0x17)
   t51 = concat(0x0, (((~(v4640) & ~(v4644)) == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4648)
   t53 = (v4657 << 0x17)
   t54 = (v4571 | v4661)
   t55 = zext<?>(v4675)
   t56 = (v4565 >> 0x2e)
   t57 = zext<?>(v4710)
   t58 = concat(0x0, (((~(v4728) & ~(v4732)) == 1) ? 0x1 : 0x0))
   t59 = concat(0x0, ((v4748 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v4752)
   t61 = zext<?>(v4760)
   t62 = zext<?>(v4768)
   t63 = (v4769 << 0x2e)
   t64 = (v4668 & v4784)
   t65 = (v4786 | v4777)
   t66 = (v4802 ^ v4800)
   t67 = (v4804 * v4800)
   t68 = (v4815 >> 0x3c)
   t69 = (v4824 >> 0x20)
   t70 = (v4826 >> (zext<64>(extract<7:0>(v4817)) & 0x3f))
   t71 = (v4833 ^ v4811)
   t72 = (v4840 * v4800)
   t73 = (v4853 ^ v4851)
   t74 = (v4855 * v4851)
   t75 = (v4866 >> 0x3c)
   t76 = (v4875 >> 0x20)
   t77 = (v4877 >> (zext<64>(extract<7:0>(v4868)) & 0x3f))
   t78 = (v4884 ^ v4862)
   t79 = (v4891 * v4851)
   t80 = (v4902 ^ v4898)
   t81 = (v4938 + v4930)
   t82 = (v4950 ^ v4948)
   t83 = (v4952 * v4948)
   t84 = (v4963 >> 0x3c)
   t85 = (v4972 >> 0x20)
   t86 = (v4974 >> (zext<64>(extract<7:0>(v4965)) & 0x3f))
   t87 = (v4981 ^ v4959)
   t88 = (v4988 * v4948)
   t89 = (v4995 ^ v4898)
   t90 = concat(0x0, ((v5021 == 0) ? 0x1 : 0x0))
   t91 = concat(0x0, ((v5021 == 1) ? 0x1 : 0x0))
   t92 = (v5044 ^ v5042)
   t93 = (v5046 * v5042)
   t94 = (v5057 >> 0x3c)
   t95 = (v5066 >> 0x20)
   t96 = (v5068 >> (zext<64>(extract<7:0>(v5059)) & 0x3f))
   t97 = (v5075 ^ v5053)
   t98 = (v5082 * v5042)
   t99 = (v5089 ^ v4898)
  t100 = concat(0x0, ((v5122 == 0) ? 0x1 : 0x0))
  t101 = concat(0x0, ((v5122 == 1) ? 0x1 : 0x0))
  t102 = (v4793 ^ v5150)
  t103 = (v5152 * v5150)
  t104 = (v5163 >> 0x3c)
  t105 = (v5172 >> 0x20)
  t106 = (v5174 >> (zext<64>(extract<7:0>(v5165)) & 0x3f))
  t107 = (v5181 ^ v5159)
  t108 = (v5188 * v5150)
  t109 = (v5195 ^ v4898)
  t110 = zext<?>(v5206)
  t111 = concat(extract<63:8>(v5207), (((v5021 == 1) ? 0x1 : 0x0) & ((v5122 == 1) ? 0x1 : 0x0)))
  t112 = concat(extract<63:8>(v5207), 0x0)
  t113 = concat(0x0, ((v5247 == 0) ? 0x1 : 0x0))
  t114 = concat(0x0, ((v5247 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v5264)
  t116 = (v5278 ^ v5274)
  t117 = (v5280 * v5274)
  t118 = (v5291 >> 0x3c)
  t119 = (v5300 >> 0x20)
  t120 = (v5302 >> (zext<64>(extract<7:0>(v5293)) & 0x3f))
  t121 = (v5309 ^ v5287)
  t122 = (v5316 * v5274)
  t123 = (v5331 ^ v5327)
  t124 = (v5333 * v5327)
  t125 = (v5344 >> 0x3c)
  t126 = (v5353 >> 0x20)
  t127 = (v5355 >> (zext<64>(extract<7:0>(v5346)) & 0x3f))
  t128 = (v5362 ^ v5340)
  t129 = (v5369 * v5327)
  t130 = (v5376 ^ v5323)
  t131 = concat(extract<63:8>(v5265), ((v5419 == 1) ? 0x1 : 0x0))
  t132 = (v5429 ^ v5427)
  t133 = (v5431 * v5427)
  t134 = (v5442 >> 0x3c)
  t135 = (v5451 >> 0x20)
  t136 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
  t137 = (v5460 ^ v5438)
  t138 = (v5467 * v5427)
  t139 = (v5474 ^ v5323)
  t140 = concat(extract<63:8>(v5207), ((v5493 == 1) ? 0x1 : 0x0))
  t141 = (v5503 ^ v5501)
  t142 = (v5505 * v5501)
  t143 = (v5516 >> 0x3c)
  t144 = (v5525 >> 0x20)
  t145 = (v5527 >> (zext<64>(extract<7:0>(v5518)) & 0x3f))
  t146 = (v5534 ^ v5512)
  t147 = (v5541 * v5501)
  t148 = (v5548 ^ v5323)
  t149 = concat(0x9b752c926b74d3, ((v5567 == 1) ? 0x1 : 0x0))
  t150 = (v5577 ^ v5575)
  t151 = (v5579 * v5575)
  t152 = (v5590 >> 0x3c)
  t153 = (v5599 >> 0x20)
  t154 = (v5601 >> (zext<64>(extract<7:0>(v5592)) & 0x3f))
  t155 = (v5608 ^ v5586)
  t156 = (v5615 * v5575)
  t157 = (v5622 ^ v5323)
  t158 = (v5659 + v5651)
  t159 = zext<?>(v5711)
  t160 = concat(extract<63:8>(v5712), (((v5493 == 1) ? 0x1 : 0x0) & ((v5419 == 1) ? 0x1 : 0x0)))
  t161 = concat(extract<63:8>(v5712), ((((v5493 == 1) ? 0x1 : 0x0) & ((v5419 == 1) ? 0x1 : 0x0)) & ((v5567 == 1) ? 0x1 : 0x0)))
  t162 = zext<?>(v5729)
  t163 = (v5867 - v5869)
  t164 = (v5777 - v5869)
  t165 = (v5972 - v5974)
  t166 = (v5976 + v5965)
  t167 = (v5992 + v5984)
  t168 = (v6111 - v6033)
  t169 = (v6205 ^ v6213)
  t170 = (v6215 - v6222)
  t171 = (v6238 - v6222)
  t172 = (v6371 - v6369)
  t173 = (v6381 + v6369)
  t174 = (v6404 * v6369)
  t175 = concat(0x0, ((v5493 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((v5493 == 1) ? 0x1 : 0x0) & ((v5567 == 1) ? 0x1 : 0x0)))
  t177 = concat(0x0, ((((v5493 == 1) ? 0x1 : 0x0) & ((v5567 == 1) ? 0x1 : 0x0)) & ((v5419 == 1) ? 0x1 : 0x0)))
  t178 = zext<?>(v6670)
  t179 = zext<?>(v6703)
  t180 = zext<?>(v6720)
  t181 = concat(extract<63:8>(v6721), (((v5247 == 1) ? 0x1 : 0x0) & ((v5021 == 1) ? 0x1 : 0x0)))
  t182 = concat(extract<63:8>(v6721), 0x0)
  t183 = (v6819 | v6812)
  t184 = (v6828 | v5249)
  t185 = (v6830 | v6821)
  t186 = (v6846 * v6844)
  t187 = (v6852 + v6848)
  t188 = (v6877 + v4397)
  t189 = (v6879 + v6891)
  t190 = (v6929 + v4904)
  t191 = zext<?>(v7275)
  t192 = zext<?>(v7396)
  t193 = zext<?>(v7607)
  t194 = zext<?>(v7668)
  t195 = zext<?>(v7729)
  t196 = zext<?>(v7760)
  t197 = zext<?>(v7881)
  t198 = (v10607 ^ v10603)
  t199 = (v10609 * v10603)
  t200 = (v10620 >> 0x3c)
  t201 = (v10629 >> 0x20)
  t202 = (v10631 >> (zext<64>(extract<7:0>(v10622)) & 0x3f))
  t203 = (v10638 ^ v10616)
  t204 = (v10657 * v10603)
  t205 = (v10670 ^ v10668)
  t206 = (v10674 * v10668)
  t207 = (v10685 >> 0x3c)
  t208 = (v10694 >> 0x20)
  t209 = (v10696 >> (zext<64>(extract<7:0>(v10687)) & 0x3f))
  t210 = (v10703 ^ v10681)
  t211 = (v10710 * v10668)
  t212 = (v10717 ^ v10664)
  t213 = concat(0x852e0538ca9f14, ((v10772 == 1) ? 0x1 : 0x0))
  t214 = (v10784 ^ v10780)
  t215 = (v10786 * v10780)
  t216 = (v10797 >> 0x3c)
  t217 = (v10806 >> 0x20)
  t218 = (v10808 >> (zext<64>(extract<7:0>(v10799)) & 0x3f))
  t219 = (v10815 ^ v10793)
  t220 = (v10839 * v10780)
  t221 = (v10846 ^ v10664)
  t222 = concat(0x0, ((v10865 == 1) ? 0x1 : 0x0))
  t223 = (v10875 ^ v10873)
  t224 = (v10879 * v10873)
  t225 = (v10890 >> 0x3c)
  t226 = (v10899 >> 0x20)
  t227 = (v10901 >> (zext<64>(extract<7:0>(v10892)) & 0x3f))
  t228 = (v10908 ^ v10886)
  t229 = (v10941 * v10873)
  t230 = (v10948 ^ v10664)
  t231 = concat(0x0, ((v10967 == 1) ? 0x1 : 0x0))
  t232 = (v10977 ^ v10975)
  t233 = (v10979 * v10975)
  t234 = (v10990 >> 0x3c)
  t235 = (v10999 >> 0x20)
  t236 = (v11001 >> (zext<64>(extract<7:0>(v10992)) & 0x3f))
  t237 = (v11008 ^ v10986)
  t238 = (v11015 * v10975)
  t239 = (v11022 ^ v10664)
  t240 = (v11062 + v11054)
  t241 = zext<?>(v11174)
  t242 = concat(extract<63:8>(v11175), (((v10865 == 1) ? 0x1 : 0x0) & ((v10772 == 1) ? 0x1 : 0x0)))
  t243 = concat(extract<63:8>(v11175), ((((v10865 == 1) ? 0x1 : 0x0) & ((v10772 == 1) ? 0x1 : 0x0)) & ((v10967 == 1) ? 0x1 : 0x0)))
  t244 = zext<?>(v11192)
  t245 = zext<?>(v11703)
  t246 = zext<?>(v11706)
  t247 = zext<?>(v11714)
  t248 = (v11723 & 0xfffffffffff00000)
  t249 = (v11715 + (v11725 * 0x2))
  t250 = (v11734 & v11732)
  t251 = (v11732 + v11743)
  t252 = (v11732 & v11743)
  t253 = (v11745 - v11747)
  t254 = (v11764 >> 0x28)
  t255 = zext<?>(v11773)
  t256 = (v11701 >> 0x27)
  t257 = zext<?>(v11788)
  t258 = zext<?>(v11791)
  t259 = zext<?>(v11799)
  t260 = zext<?>(v11802)
  t261 = zext<?>(v11810)
  t262 = (v11822 & v11818)
  t263 = (v11754 & v11818)
  t264 = (v11820 >> 0x28)
  t265 = zext<?>(v11853)
  t266 = zext<?>(v11864)
  t267 = zext<?>(v11880)
  t268 = (v11756 & v11818)
  t269 = zext<?>(v11904)
  t270 = (v11905 << 0x28)
  t271 = (v11913 | v11889)
  t272 = -(v11920)
  t273 = (v11993 + v11920)
  t274 = (v12029 & v12031)
  t275 = (v12033 + v12033)
  t276 = (v12048 + v12031)
  t277 = (v12050 - v12040)
  t278 = (v12111 & v11818)
  t279 = (v12058 & v11818)
  t280 = (v12127 >> 0x28)
  t281 = (v12031 >> 0x27)
  t282 = zext<?>(v12143)
  t283 = zext<?>(v12159)
  t284 = (v12060 & v11818)
  t285 = zext<?>(v12183)
  t286 = zext<?>(v12192)
  t287 = (v12193 << 0x28)
  t288 = (v12168 - v12210)
  t289 = (v12218 + v12201)
  t290 = (v12070 - v12242)
  t291 = (v12281 - v12226)
  t292 = (v12423 - v12416)
  t293 = (v12441 - v12435)
  t294 = (v12435 + v12416)
  t295 = (v12425 - v12465)
  t296 = (v12483 - v12463)
  t297 = (v12536 + v12528)
  t298 = (v12762 - v12416)
  t299 = (v12764 - v12747)
  t300 = concat(0x0, (((v10967 == 1) ? 0x1 : 0x0) & ((v10865 == 1) ? 0x1 : 0x0)))
  t301 = concat(0x0, ((((v10967 == 1) ? 0x1 : 0x0) & ((v10865 == 1) ? 0x1 : 0x0)) & ((v10772 == 1) ? 0x1 : 0x0)))
  t302 = zext<?>(v13150)
  t303 = zext<?>(v13163)
  t304 = (v13296 + v11026)
  t305 = extract<63:56>(v2059)
  t306 = extract<55:48>(v2059)
  t307 = extract<47:40>(v2059)
  t308 = extract<39:32>(v2059)
  t309 = extract<31:24>(v2059)
  t310 = extract<23:16>(v2059)
  t311 = extract<15:8>(v2059)
  t312 = extract<63:56>(v2050)
  t313 = extract<55:48>(v2050)
  t314 = extract<47:40>(v2050)
  t315 = extract<39:32>(v2050)
  t316 = extract<31:24>(v2050)
  t317 = extract<23:16>(v2050)
  t318 = extract<15:8>(v2050)
  t319 = extract<63:56>(v2056)
  t320 = extract<55:48>(v2056)
  t321 = extract<47:40>(v2056)
  t322 = extract<39:32>(v2056)
  t323 = extract<31:24>(v2056)
  t324 = extract<23:16>(v2056)
  t325 = extract<15:8>(v2056)
  t326 = extract<63:56>(v2048)
  t327 = extract<55:48>(v2048)
  t328 = extract<47:40>(v2048)
  t329 = extract<39:32>(v2048)
  t330 = extract<31:24>(v2048)
  t331 = extract<23:16>(v2048)
  t332 = extract<15:8>(v2048)
  t333 = extract<63:56>(v2049)
  t334 = extract<55:48>(v2049)
  t335 = extract<47:40>(v2049)
  t336 = extract<39:32>(v2049)
  t337 = extract<31:24>(v2049)
  t338 = extract<23:16>(v2049)
  t339 = extract<15:8>(v2049)
  t340 = extract<63:56>(v2055)
  t341 = extract<55:48>(v2055)
  t342 = extract<47:40>(v2055)
  t343 = extract<39:32>(v2055)
  t344 = extract<31:24>(v2055)
  t345 = extract<23:16>(v2055)
  t346 = extract<15:8>(v2055)
  t347 = extract<63:56>(v2054)
  t348 = extract<55:48>(v2054)
  t349 = extract<47:40>(v2054)
  t350 = extract<39:32>(v2054)
  t351 = extract<31:24>(v2054)
  t352 = extract<23:16>(v2054)
  t353 = extract<15:8>(v2054)
  t354 = extract<63:56>(v2051)
  t355 = extract<55:48>(v2051)
  t356 = extract<47:40>(v2051)
  t357 = extract<39:32>(v2051)
  t358 = extract<31:24>(v2051)
  t359 = extract<23:16>(v2051)
  t360 = extract<15:8>(v2051)
  t361 = extract<63:56>(v2247)
  t362 = extract<55:48>(v2247)
  t363 = extract<47:40>(v2247)
  t364 = extract<39:32>(v2247)
  t365 = extract<31:24>(v2247)
  t366 = extract<23:16>(v2247)
  t367 = extract<15:8>(v2247)
  t368 = extract<63:56>(v2058)
  t369 = extract<55:48>(v2058)
  t370 = extract<47:40>(v2058)
  t371 = extract<39:32>(v2058)
  t372 = extract<31:24>(v2058)
  t373 = extract<23:16>(v2058)
  t374 = extract<15:8>(v2058)
  t375 = extract<63:56>(v2053)
  t376 = extract<55:48>(v2053)
  t377 = extract<47:40>(v2053)
  t378 = extract<39:32>(v2053)
  t379 = extract<31:24>(v2053)
  t380 = extract<23:16>(v2053)
  t381 = extract<15:8>(v2053)
  t382 = extract<63:56>(v2057)
  t383 = extract<55:48>(v2057)
  t384 = extract<47:40>(v2057)
  t385 = extract<39:32>(v2057)
  t386 = extract<31:24>(v2057)
  t387 = extract<23:16>(v2057)
  t388 = extract<15:8>(v2057)
  t389 = extract<63:56>(v2807)
  t390 = extract<55:48>(v2807)
  t391 = extract<47:40>(v2807)
  t392 = extract<39:32>(v2807)
  t393 = extract<31:24>(v2807)
  t394 = extract<23:16>(v2807)
  t395 = extract<15:8>(v2807)
  t396 = extract<63:56>(v2957)
  t397 = extract<55:48>(v2957)
  t398 = extract<47:40>(v2957)
  t399 = extract<39:32>(v2957)
  t400 = extract<31:24>(v2957)
  t401 = extract<23:16>(v2957)
  t402 = extract<15:8>(v2957)
  t403 = extract<63:56>(v2970)
  t404 = extract<55:48>(v2970)
  t405 = extract<47:40>(v2970)
  t406 = extract<39:32>(v2970)
  t407 = extract<31:24>(v2970)
  t408 = extract<23:16>(v2970)
  t409 = extract<15:8>(v2970)
  t410 = extract<63:56>(v2985)
  t411 = extract<55:48>(v2985)
  t412 = extract<47:40>(v2985)
  t413 = extract<39:32>(v2985)
  t414 = extract<31:24>(v2985)
  t415 = extract<23:16>(v2985)
  t416 = extract<15:8>(v2985)
  t417 = extract<63:56>(v2998)
  t418 = extract<55:48>(v2998)
  t419 = extract<47:40>(v2998)
  t420 = extract<39:32>(v2998)
  t421 = extract<31:24>(v2998)
  t422 = extract<23:16>(v2998)
  t423 = extract<15:8>(v2998)
  t424 = extract<63:56>(v3011)
  t425 = extract<55:48>(v3011)
  t426 = extract<47:40>(v3011)
  t427 = extract<39:32>(v3011)
  t428 = extract<31:24>(v3011)
  t429 = extract<23:16>(v3011)
  t430 = extract<15:8>(v3011)
  t431 = extract<63:56>(v3024)
  t432 = extract<55:48>(v3024)
  t433 = extract<47:40>(v3024)
  t434 = extract<39:32>(v3024)
  t435 = extract<31:24>(v3024)
  t436 = extract<23:16>(v3024)
  t437 = extract<15:8>(v3024)
  t438 = extract<63:56>(v3050)
  t439 = extract<55:48>(v3050)
  t440 = extract<47:40>(v3050)
  t441 = extract<39:32>(v3050)
  t442 = extract<31:24>(v3050)
  t443 = extract<23:16>(v3050)
  t444 = extract<15:8>(v3050)
  t445 = extract<63:56>(v4003)
  t446 = extract<55:48>(v4003)
  t447 = extract<47:40>(v4003)
  t448 = extract<39:32>(v4003)
  t449 = extract<31:24>(v4003)
  t450 = extract<23:16>(v4003)
  t451 = extract<15:8>(v4003)
  t452 = extract<63:56>(v4397)
  t453 = extract<55:48>(v4397)
  t454 = extract<47:40>(v4397)
  t455 = extract<39:32>(v4397)
  t456 = extract<31:24>(v4397)
  t457 = extract<23:16>(v4397)
  t458 = extract<15:8>(v4397)
  t459 = extract<31:0>(v4565)
  t460 = (v4567 & 0x7fffff)
  t461 = -(v4570)
  t462 = (extract<31:0>(v4624) + extract<31:0>(v4646))
  t463 = (v4648 & 0x7fffff)
  t464 = extract<31:0>(v4703)
  t465 = -(v4675)
  t466 = (extract<31:0>(v4750) & extract<31:0>(v4646))
  t467 = (v4752 | extract<31:0>(v4734))
  t468 = (v4760 + v4710)
  t469 = extract<63:56>(v4904)
  t470 = extract<55:48>(v4904)
  t471 = extract<47:40>(v4904)
  t472 = extract<39:32>(v4904)
  t473 = extract<31:24>(v4904)
  t474 = extract<23:16>(v4904)
  t475 = extract<15:8>(v4904)
  t476 = (v4999 - v5006)
  t477 = ((v5021 == 1) ? 0x1 : 0x0)
  t478 = (v5093 - v5100)
  t479 = extract<31:0>(v5036)
  t480 = (v5199 - v5225)
  t481 = extract<31:0>(v5262)
  t482 = ((v5247 == 1) ? 0x1 : 0x0)
  t483 = (v5404 - v5411)
  t484 = ((v5419 == 1) ? 0x1 : 0x0)
  t485 = (v5478 - v5485)
  t486 = ((v5493 == 1) ? 0x1 : 0x0)
  t487 = (v5552 - v5559)
  t488 = ((v5567 == 1) ? 0x1 : 0x0)
  t489 = extract<31:0>(v5495)
  t490 = ((((v5493 == 1) ? 0x1 : 0x0) & ((v5419 == 1) ? 0x1 : 0x0)) & ((v5567 == 1) ? 0x1 : 0x0))
  t491 = zext<?>(v5728)
  t492 = extract<63:56>(v5942)
  t493 = extract<55:48>(v5942)
  t494 = extract<47:40>(v5942)
  t495 = extract<39:32>(v5942)
  t496 = extract<31:24>(v5942)
  t497 = extract<23:16>(v5942)
  t498 = extract<15:8>(v5942)
  t499 = extract<63:56>(v6173)
  t500 = extract<55:48>(v6173)
  t501 = extract<47:40>(v6173)
  t502 = extract<39:32>(v6173)
  t503 = extract<31:24>(v6173)
  t504 = extract<23:16>(v6173)
  t505 = extract<15:8>(v6173)
  t506 = extract<63:56>(v6288)
  t507 = extract<55:48>(v6288)
  t508 = extract<47:40>(v6288)
  t509 = extract<39:32>(v6288)
  t510 = extract<31:24>(v6288)
  t511 = extract<23:16>(v6288)
  t512 = extract<15:8>(v6288)
  t513 = extract<63:56>(v6385)
  t514 = extract<55:48>(v6385)
  t515 = extract<47:40>(v6385)
  t516 = extract<39:32>(v6385)
  t517 = extract<31:24>(v6385)
  t518 = extract<23:16>(v6385)
  t519 = extract<15:8>(v6385)
  t520 = extract<31:0>(v6663)
  t521 = ((((v5493 == 1) ? 0x1 : 0x0) & ((v5567 == 1) ? 0x1 : 0x0)) & ((v5419 == 1) ? 0x1 : 0x0))
  t522 = zext<?>(v6702)
  t523 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v6867, v6868, v6869, v6870, v6871, v6872, v6873, v6874)
  t524 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t525 = concat(v6394, v6395, v6396, v6397, v6398, v6399, v6400, v6401, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t526 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t527 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v6297, v6298, v6299, v6300, v6301, v6302, v6303, v6304)
  t528 = concat(v6182, v6183, v6184, v6185, v6186, v6187, v6188, v6189, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t529 = concat(v5951, v5952, v5953, v5954, v5955, v5956, v5957, v5958, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t530 = extract<63:56>(v7185)
  t531 = extract<55:48>(v7185)
  t532 = extract<47:40>(v7185)
  t533 = extract<39:32>(v7185)
  t534 = extract<31:24>(v7185)
  t535 = extract<23:16>(v7185)
  t536 = extract<15:8>(v7185)
  t537 = extract<63:56>(v9066)
  t538 = extract<55:48>(v9066)
  t539 = extract<47:40>(v9066)
  t540 = extract<39:32>(v9066)
  t541 = extract<31:24>(v9066)
  t542 = extract<23:16>(v9066)
  t543 = extract<15:8>(v9066)
  t544 = extract<63:56>(v9092)
  t545 = extract<55:48>(v9092)
  t546 = extract<47:40>(v9092)
  t547 = extract<39:32>(v9092)
  t548 = extract<31:24>(v9092)
  t549 = extract<23:16>(v9092)
  t550 = extract<15:8>(v9092)
  t551 = extract<63:56>(v9105)
  t552 = extract<55:48>(v9105)
  t553 = extract<47:40>(v9105)
  t554 = extract<39:32>(v9105)
  t555 = extract<31:24>(v9105)
  t556 = extract<23:16>(v9105)
  t557 = extract<15:8>(v9105)
  t558 = extract<63:56>(v9118)
  t559 = extract<55:48>(v9118)
  t560 = extract<47:40>(v9118)
  t561 = extract<39:32>(v9118)
  t562 = extract<31:24>(v9118)
  t563 = extract<23:16>(v9118)
  t564 = extract<15:8>(v9118)
  t565 = (v10757 - v10764)
  t566 = ((v10772 == 1) ? 0x1 : 0x0)
  t567 = (v10850 - v10857)
  t568 = ((v10865 == 1) ? 0x1 : 0x0)
  t569 = (v10952 - v10959)
  t570 = ((v10967 == 1) ? 0x1 : 0x0)
  t571 = extract<63:56>(v11026)
  t572 = extract<55:48>(v11026)
  t573 = extract<47:40>(v11026)
  t574 = extract<39:32>(v11026)
  t575 = extract<31:24>(v11026)
  t576 = extract<23:16>(v11026)
  t577 = extract<15:8>(v11026)
  t578 = extract<31:0>(v10867)
  t579 = ((((v10865 == 1) ? 0x1 : 0x0) & ((v10772 == 1) ? 0x1 : 0x0)) & ((v10967 == 1) ? 0x1 : 0x0))
  t580 = zext<?>(v11191)
  t581 = extract<31:0>(v11701)
  t582 = (v11703 & 0xfffff)
  t583 = (v11706 + v11706)
  t584 = (extract<31:0>(v11766) & 0xfffff)
  t585 = extract<31:0>(v11781)
  t586 = (v11788 & 0x1)
  t587 = extract<31:0>((v11792 + (v11774 * 0x2)))
  t588 = (extract<31:0>(v11781) & 0x1e00000)
  t589 = (v11802 | v11799)
  t590 = (v11736 - v11715)
  t591 = (v11810 + zext<?>(v11847))
  t592 = (v11853 & extract<31:0>(v11838))
  t593 = (v11831 - v11824)
  t594 = ((v11853 + extract<31:0>(v11838)) + zext<?>(v11874))
  t595 = (v11831 - v11889)
  t596 = (v11880 - (v11864 + zext<?>(v11898)))
  t597 = extract<63:56>(v11997)
  t598 = extract<55:48>(v11997)
  t599 = extract<47:40>(v11997)
  t600 = extract<39:32>(v11997)
  t601 = extract<31:24>(v11997)
  t602 = extract<23:16>(v11997)
  t603 = extract<15:8>(v11997)
  t604 = (extract<31:0>(v12136) & 0x78e38d)
  t605 = (v12120 - v12113)
  t606 = (extract<31:0>(v12129) + zext<?>(v12153))
  t607 = (v12120 - v12168)
  t608 = (v12159 - (v12143 + zext<?>(v12177)))
  t609 = (v12183 + 0xffbc71c6)
  t610 = extract<63:56>(v12336)
  t611 = extract<55:48>(v12336)
  t612 = extract<47:40>(v12336)
  t613 = extract<39:32>(v12336)
  t614 = extract<31:24>(v12336)
  t615 = extract<23:16>(v12336)
  t616 = extract<15:8>(v12336)
  t617 = extract<63:56>(v12550)
  t618 = extract<55:48>(v12550)
  t619 = extract<47:40>(v12550)
  t620 = extract<39:32>(v12550)
  t621 = extract<31:24>(v12550)
  t622 = extract<23:16>(v12550)
  t623 = extract<15:8>(v12550)
  t624 = extract<31:0>(v13143)
  t625 = ((((v10967 == 1) ? 0x1 : 0x0) & ((v10865 == 1) ? 0x1 : 0x0)) & ((v10772 == 1) ? 0x1 : 0x0))
  t626 = zext<?>(v13162)
  t627 = extract<63:56>(v13304)
  t628 = extract<55:48>(v13304)
  t629 = extract<47:40>(v13304)
  t630 = extract<39:32>(v13304)
  t631 = extract<31:24>(v13304)
  t632 = extract<23:16>(v13304)
  t633 = extract<15:8>(v13304)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d9ea38: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180bd4069: mov rbp, rsp
    rbp = v2770;

    // 0x180bd4073: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180bd407b: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x180bd4080: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180bd408c: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180bd4095: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180bd409d: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x180bd40d0: mov rsi, rcx
    rsi = v2867;

    // 0x180bd40ea: add rdx, rdi
    rdx = v2899;

    // 0x180bd40f7: mov rdi, r8
    rdi = v2835;

    // 0x180bd4117: mov r9, rdi
    r9 = v2917;

    // 0x180bd4127: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x180bd4133: imul rdi, qword ptr [r12 + 0xa0]
    rdi = t1;

    // 0x180bd4140: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x180bd414f: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180bd415e: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x180bd416d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180bd4188: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180bd41b5: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180bd41df: mov rsi, rcx
    rsi = v2867;

    // 0x180bd41f9: add rdx, r8
    rdx = v3148;

    // 0x180bd4218: mov rsi, rcx
    rsi = v2867;

    // 0x180bd4232: add rdx, r8
    rdx = v3201;

    // 0x180bd4257: mov rsi, rcx
    rsi = v2867;

    // 0x180bd4271: add rdx, r8
    rdx = v3265;

    // 0x180bd4296: mov rsi, rcx
    rsi = v2867;

    // 0x180bd42b0: add rdx, r8
    rdx = v3329;

    // 0x180bd42d5: mov rsi, rcx
    rsi = v2867;

    // 0x180bd42ef: add rdx, r8
    rdx = v3393;

    // 0x180bd4314: mov rsi, rcx
    rsi = v2867;

    // 0x180bd432e: add rdx, r8
    rdx = v3457;

    // 0x180bd43a0: sub rdx, rcx
    rdx = v3595;

    // 0x180bd43a3: add r8, rcx
    r8 = v3587;

    // 0x180bd43aa: add r8, rdx
    r8 = v3611;

    // 0x180bd43b7: mov r9, rbx
    r9 = v3475;

    // 0x180bd43ba: mov rax, rbx
    rax = v3475;

    // 0x180bd43bd: xor rax, rdx
    rax = v3631;

    // 0x180bd43c4: mov rcx, rax
    rcx = v3644;

    // 0x180bd43cb: mov rsi, rax
    rsi = v3644;

    // 0x180bd43e2: mov r11, rbx
    r11 = v3475;

    // 0x180bd43e5: xor r11, r10
    r11 = v3680;

    // 0x180bd43ec: mov rcx, r11
    rcx = v3691;

    // 0x180bd43f3: mov rax, r11
    rax = v3691;

    // 0x180bd4415: mov r11, rbx
    r11 = v3475;

    // 0x180bd4418: xor r11, r10
    r11 = v3742;

    // 0x180bd441f: mov rcx, r11
    rcx = v3753;

    // 0x180bd4426: mov rbx, r11
    rbx = v3753;

    // 0x180bd445e: mov r11, r9
    r11 = v3633;

    // 0x180bd4468: xor r11, r10
    r11 = v3819;

    // 0x180bd446f: mov rcx, r11
    rcx = v3841;

    // 0x180bd4476: mov rbx, r11
    rbx = v3841;

    // 0x180bd44a9: mov r10, r9
    r10 = v3633;

    // 0x180bd44ac: xor r10, rsi
    r10 = v3913;

    // 0x180bd44b3: mov rcx, r10
    rcx = v3924;

    // 0x180bd44ba: mov r11, r10
    r11 = v3924;

    // 0x180bd44f3: mov rdi, r14
    rdi = v2805;

    // 0x180bd44f6: mov r11, r14
    r11 = v2805;

    // 0x180bd44f9: xor r11, rdx
    r11 = t2;

    // 0x180bd44fc: imul r11, rdx
    r11 = t3;

    // 0x180bd4500: mov rcx, r11
    rcx = v4014;

    // 0x180bd4503: shr rcx, 0x3c
    rcx = t4;

    // 0x180bd4507: mov r10, r11
    r10 = v4014;

    // 0x180bd450a: shr r10, 0x20
    r10 = t5;

    // 0x180bd450e: shr r10, cl
    r10 = t6;

    // 0x180bd451b: xor r14, rbx
    r14 = t7;

    // 0x180bd451e: imul r14, rbx
    r14 = t8;

    // 0x180bd4522: mov rcx, r14
    rcx = v4052;

    // 0x180bd4525: shr rcx, 0x3c
    rcx = t9;

    // 0x180bd4529: mov rax, r14
    rax = v4052;

    // 0x180bd452c: shr rax, 0x20
    rax = t10;

    // 0x180bd4530: shr rax, cl
    rax = t11;

    // 0x180bd4533: xor r10, r11
    r10 = t12;

    // 0x180bd4536: imul r10, rdx
    r10 = t13;

    // 0x180bd453a: xor rax, r14
    rax = t14;

    // 0x180bd453d: imul rax, rbx
    rax = t15;

    // 0x180bd4541: xor r10, rax
    r10 = t16;

    // 0x180bd454e: xor rdx, r10
    rdx = t17;

    // 0x180bd455b: mov r11, rdi
    r11 = v4003;

    // 0x180bd455e: xor r11, r10
    r11 = t18;

    // 0x180bd4561: imul r11, r10
    r11 = t19;

    // 0x180bd4565: mov rcx, r11
    rcx = v4130;

    // 0x180bd4568: shr rcx, 0x3c
    rcx = t20;

    // 0x180bd456c: mov rbx, r11
    rbx = v4130;

    // 0x180bd456f: shr rbx, 0x20
    rbx = t21;

    // 0x180bd4573: shr rbx, cl
    rbx = t22;

    // 0x180bd4576: xor rbx, r11
    rbx = t23;

    // 0x180bd4579: imul rbx, r10
    rbx = t24;

    // 0x180bd457d: xor rbx, rax
    rbx = t25;

    // 0x180bd458a: xor r11, rbx
    r11 = t26;

    // 0x180bd4597: mov rbx, rdi
    rbx = v4003;

    // 0x180bd459e: xor rbx, r10
    rbx = t27;

    // 0x180bd45a1: imul rbx, r10
    rbx = t28;

    // 0x180bd45a5: mov rcx, rbx
    rcx = v4208;

    // 0x180bd45a8: shr rcx, 0x3c
    rcx = t29;

    // 0x180bd45ac: mov r14, rbx
    r14 = v4208;

    // 0x180bd45af: shr r14, 0x20
    r14 = t30;

    // 0x180bd45b3: shr r14, cl
    r14 = t31;

    // 0x180bd45b6: or r11, rdx
    r11 = t32;

    // 0x180bd45b9: xor r14, rbx
    r14 = t33;

    // 0x180bd45bc: imul r14, r10
    r14 = t34;

    // 0x180bd45c0: xor r14, rax
    r14 = t35;

    // 0x180bd45cd: xor rcx, r14
    rcx = t36;

    // 0x180bd45da: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2945;

    // 0x180bd45ea: sub r9, r15
    r9 = v4293;

    // 0x180bd4601: or rcx, r11
    rcx = t37;

    // 0x180bd4612: sete sil
    rsi = t38;

    // 0x180bd4620: xor rdi, r8
    rdi = t39;

    // 0x180bd4623: imul rdi, r8
    rdi = t40;

    // 0x180bd4627: mov rcx, rdi
    rcx = v4357;

    // 0x180bd462a: shr rcx, 0x3c
    rcx = t41;

    // 0x180bd462e: mov rbx, rdi
    rbx = v4357;

    // 0x180bd4631: shr rbx, 0x20
    rbx = t42;

    // 0x180bd4635: shr rbx, cl
    rbx = t43;

    // 0x180bd4638: xor rbx, rdi
    rbx = t44;

    // 0x180bd463b: imul rbx, r8
    rbx = t45;

    // 0x180bd463f: xor rbx, rax
    rbx = t46;

    // 0x180bd4649: mov rax, qword ptr [rbp - 0x60]
    rax = v2792;

    // 0x180bd464d: add rax, r15
    rax = v4415;

    // 0x180bd4654: add r15, r9
    r15 = v4324;

    // 0x180bd4657: mov rax, rbx
    rax = v4397;

    // 0x180bd465a: sub rax, r15
    rax = v4444;

    // 0x180bd4667: add rcx, rax
    rcx = t47;

    // 0x180bd4679: mov rax, qword ptr [rbp - 0x30]
    rax = v3566;

    // 0x180bd467f: add r15, rcx
    r15 = v4482;

    // 0x180bd468c: sub rcx, r15
    rcx = v4514;

    // 0x180bd469a: mov r8, rcx
    r8 = v4537;

    // 0x180bd46ac: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2970;

    // 0x180bd46b0: lea esi, [rdi + r10]
    rsi = t48;

    // 0x180bd46b4: and esi, ecx
    rsi = t49;

    // 0x180bd46b6: mov rax, r10
    rax = v4344;

    // 0x180bd46c4: mov rdx, rax
    rdx = v4591;

    // 0x180bd46d6: mov rcx, rdi
    rcx = v4565;

    // 0x180bd46d9: shr rcx, 0x17
    rcx = t50;

    // 0x180bd46e2: seta al
    rax = t51;

    // 0x180bd46e5: add ecx, eax
    rcx = t52;

    // 0x180bd46e7: lea r14d, [rcx + rdx]
    r14 = t52;

    // 0x180bd46eb: mov r13d, r14d
    r13 = t52;

    // 0x180bd46ee: shl r14, 0x17
    r14 = t53;

    // 0x180bd46f2: or rsi, r14
    rsi = t54;

    // 0x180bd46f5: and r13d, ebx
    r13 = t55;

    // 0x180bd46f8: mov rdx, r10
    rdx = v4344;

    // 0x180bd4706: shr rdi, 0x2e
    rdi = t56;

    // 0x180bd470a: add edi, edx
    rdi = t57;

    // 0x180bd4712: seta r14b
    r14 = t58;

    // 0x180bd471f: sete r11b
    r11 = t59;

    // 0x180bd4723: and r11d, eax
    r11 = t60;

    // 0x180bd4726: or r11d, r14d
    r11 = t61;

    // 0x180bd4729: add r11d, edi
    r11 = t62;

    // 0x180bd472c: shl r11, 0x2e
    r11 = t63;

    // 0x180bd473a: and rsi, rax
    rsi = t64;

    // 0x180bd473d: or rsi, r11
    rsi = t65;

    // 0x180bd474a: mov rdi, rsi
    rdi = v4793;

    // 0x180bd474d: xor rdi, rax
    rdi = t66;

    // 0x180bd4750: imul rdi, rax
    rdi = t67;

    // 0x180bd4754: mov rcx, rdi
    rcx = v4811;

    // 0x180bd4757: shr rcx, 0x3c
    rcx = t68;

    // 0x180bd475b: mov rdx, rdi
    rdx = v4811;

    // 0x180bd475e: shr rdx, 0x20
    rdx = t69;

    // 0x180bd4762: shr rdx, cl
    rdx = t70;

    // 0x180bd4765: xor rdx, rdi
    rdx = t71;

    // 0x180bd4768: imul rdx, rax
    rdx = t72;

    // 0x180bd4776: mov r14, rsi
    r14 = v4793;

    // 0x180bd4779: xor r14, rdi
    r14 = t73;

    // 0x180bd477c: imul r14, rdi
    r14 = t74;

    // 0x180bd4780: mov rcx, r14
    rcx = v4862;

    // 0x180bd4783: shr rcx, 0x3c
    rcx = t75;

    // 0x180bd4787: mov rax, r14
    rax = v4862;

    // 0x180bd478a: shr rax, 0x20
    rax = t76;

    // 0x180bd478e: shr rax, cl
    rax = t77;

    // 0x180bd4791: xor rax, r14
    rax = t78;

    // 0x180bd4794: imul rax, rdi
    rax = t79;

    // 0x180bd4798: mov rcx, rdx
    rcx = v4847;

    // 0x180bd479b: xor rcx, rax
    rcx = t80;

    // 0x180bd47a5: sub rcx, r15
    rcx = v4904;

    // 0x180bd47a8: sub rcx, r8
    rcx = v4922;

    // 0x180bd47b5: add r8, rcx
    r8 = t81;

    // 0x180bd47c2: mov rbx, rsi
    rbx = v4793;

    // 0x180bd47c5: xor rbx, r14
    rbx = t82;

    // 0x180bd47c8: imul rbx, r14
    rbx = t83;

    // 0x180bd47cc: mov rcx, rbx
    rcx = v4959;

    // 0x180bd47cf: shr rcx, 0x3c
    rcx = t84;

    // 0x180bd47d3: mov r13, rbx
    r13 = v4959;

    // 0x180bd47d6: shr r13, 0x20
    r13 = t85;

    // 0x180bd47da: shr r13, cl
    r13 = t86;

    // 0x180bd47dd: xor r13, rbx
    r13 = t87;

    // 0x180bd47e0: imul r13, r14
    r13 = t88;

    // 0x180bd47e4: xor r13, rax
    r13 = t89;

    // 0x180bd47f6: setne dl
    rdx = t90;

    // 0x180bd4800: sete r10b
    r10 = t91;

    // 0x180bd4812: mov r14, rsi
    r14 = v4793;

    // 0x180bd4815: xor r14, rbx
    r14 = t92;

    // 0x180bd4818: imul r14, rbx
    r14 = t93;

    // 0x180bd481c: mov rcx, r14
    rcx = v5053;

    // 0x180bd481f: shr rcx, 0x3c
    rcx = t94;

    // 0x180bd4823: mov r13, r14
    r13 = v5053;

    // 0x180bd4826: shr r13, 0x20
    r13 = t95;

    // 0x180bd482a: shr r13, cl
    r13 = t96;

    // 0x180bd482d: xor r13, r14
    r13 = t97;

    // 0x180bd4830: imul r13, rbx
    r13 = t98;

    // 0x180bd4834: xor r13, rax
    r13 = t99;

    // 0x180bd4849: setne dl
    rdx = t100;

    // 0x180bd4853: sete r11b
    r11 = t101;

    // 0x180bd4868: xor rsi, rbx
    rsi = t102;

    // 0x180bd486b: imul rsi, rbx
    rsi = t103;

    // 0x180bd486f: mov rcx, rsi
    rcx = v5159;

    // 0x180bd4872: shr rcx, 0x3c
    rcx = t104;

    // 0x180bd4876: mov rdx, rsi
    rdx = v5159;

    // 0x180bd4879: shr rdx, 0x20
    rdx = t105;

    // 0x180bd487d: shr rdx, cl
    rdx = t106;

    // 0x180bd4880: xor rdx, rsi
    rdx = t107;

    // 0x180bd4883: imul rdx, rbx
    rdx = t108;

    // 0x180bd4887: xor rdx, rax
    rdx = t109;

    // 0x180bd488a: mov r13d, r10d
    r13 = t110;

    // 0x180bd488d: and r13b, r11b
    r13 = t111;

    // 0x180bd4890: mov r10, qword ptr [rbp - 0x30]
    r10 = v3566;

    // 0x180bd4894: and r13b, r10b
    r13 = t112;

    // 0x180bd48a8: setne cl
    rcx = t113;

    // 0x180bd48b2: sete sil
    rsi = t114;

    // 0x180bd48b6: mov r14d, esi
    r14 = t115;

    // 0x180bd48c6: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4003;

    // 0x180bd48ca: mov rsi, rdi
    rsi = v5276;

    // 0x180bd48cd: xor rsi, rdx
    rsi = t116;

    // 0x180bd48d0: imul rsi, rdx
    rsi = t117;

    // 0x180bd48d4: mov rcx, rsi
    rcx = v5287;

    // 0x180bd48d7: shr rcx, 0x3c
    rcx = t118;

    // 0x180bd48db: mov rax, rsi
    rax = v5287;

    // 0x180bd48de: shr rax, 0x20
    rax = t119;

    // 0x180bd48e2: shr rax, cl
    rax = t120;

    // 0x180bd48e5: xor rax, rsi
    rax = t121;

    // 0x180bd48e8: imul rax, rdx
    rax = t122;

    // 0x180bd48f6: mov r11, r12
    r11 = v2673;

    // 0x180bd48f9: mov r12, rdi
    r12 = v5276;

    // 0x180bd48fc: xor r12, rdx
    r12 = t123;

    // 0x180bd48ff: imul r12, rdx
    r12 = t124;

    // 0x180bd4903: mov rcx, r12
    rcx = v5340;

    // 0x180bd4906: shr rcx, 0x3c
    rcx = t125;

    // 0x180bd490a: mov rsi, r12
    rsi = v5340;

    // 0x180bd490d: shr rsi, 0x20
    rsi = t126;

    // 0x180bd4911: shr rsi, cl
    rsi = t127;

    // 0x180bd4914: xor rsi, r12
    rsi = t128;

    // 0x180bd4917: imul rsi, rdx
    rsi = t129;

    // 0x180bd492a: xor rsi, rax
    rsi = t130;

    // 0x180bd493a: sete r14b
    r14 = t131;

    // 0x180bd494c: mov rsi, rdi
    rsi = v5276;

    // 0x180bd494f: xor rsi, rdx
    rsi = t132;

    // 0x180bd4952: imul rsi, rdx
    rsi = t133;

    // 0x180bd4956: mov rcx, rsi
    rcx = v5438;

    // 0x180bd4959: shr rcx, 0x3c
    rcx = t134;

    // 0x180bd495d: mov r12, rsi
    r12 = v5438;

    // 0x180bd4960: shr r12, 0x20
    r12 = t135;

    // 0x180bd4964: shr r12, cl
    r12 = t136;

    // 0x180bd4967: xor r12, rsi
    r12 = t137;

    // 0x180bd496a: imul r12, rdx
    r12 = t138;

    // 0x180bd496e: xor r12, rax
    r12 = t139;

    // 0x180bd497e: sete r13b
    r13 = t140;

    // 0x180bd4990: mov rsi, rdi
    rsi = v5276;

    // 0x180bd4993: xor rsi, rdx
    rsi = t141;

    // 0x180bd4996: imul rsi, rdx
    rsi = t142;

    // 0x180bd499a: mov rcx, rsi
    rcx = v5512;

    // 0x180bd499d: shr rcx, 0x3c
    rcx = t143;

    // 0x180bd49a1: mov r12, rsi
    r12 = v5512;

    // 0x180bd49a4: shr r12, 0x20
    r12 = t144;

    // 0x180bd49a8: shr r12, cl
    r12 = t145;

    // 0x180bd49ab: xor r12, rsi
    r12 = t146;

    // 0x180bd49ae: imul r12, rdx
    r12 = t147;

    // 0x180bd49b2: xor r12, rax
    r12 = t148;

    // 0x180bd49c2: sete bl
    rbx = t149;

    // 0x180bd49d2: mov rsi, rdi
    rsi = v5276;

    // 0x180bd49d5: xor rsi, rdx
    rsi = t150;

    // 0x180bd49d8: imul rsi, rdx
    rsi = t151;

    // 0x180bd49dc: mov rcx, rsi
    rcx = v5586;

    // 0x180bd49df: shr rcx, 0x3c
    rcx = t152;

    // 0x180bd49e3: mov r12, rsi
    r12 = v5586;

    // 0x180bd49e6: shr r12, 0x20
    r12 = t153;

    // 0x180bd49ea: shr r12, cl
    r12 = t154;

    // 0x180bd49ed: xor r12, rsi
    r12 = t155;

    // 0x180bd49f0: imul r12, rdx
    r12 = t156;

    // 0x180bd49f4: xor r12, rax
    r12 = t157;

    // 0x180bd49f7: sub r12, r15
    r12 = v5626;

    // 0x180bd49fa: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4537;

    // 0x180bd49fe: sub r12, rcx
    r12 = v5633;

    // 0x180bd4a01: sub r12, r8
    r12 = v5643;

    // 0x180bd4a0e: add rax, r12
    rax = t158;

    // 0x180bd4a11: add r9, qword ptr [rbp - 0x58]
    r9 = v4417;

    // 0x180bd4a15: add r9, qword ptr [rbp - 0x20]
    r9 = v5669;

    // 0x180bd4a19: add r9, rcx
    r9 = v5677;

    // 0x180bd4a1c: add r9, r8
    r9 = v5685;

    // 0x180bd4a2c: mov ecx, r13d
    rcx = t159;

    // 0x180bd4a2f: and cl, r14b
    rcx = t160;

    // 0x180bd4a32: and cl, bl
    rcx = t161;

    // 0x180bd4a34: movzx ecx, cl
    rcx = t162;

    // 0x180bd4a3e: mov r10, rcx
    r10 = v5732;

    // 0x180bd4a45: add rdx, rax
    rdx = v5703;

    // 0x180bd4a48: mov rsi, rdx
    rsi = v5756;

    // 0x180bd4a4f: mov rdx, rdi
    rdx = v5276;

    // 0x180bd4a52: mov rax, rdi
    rax = v5276;

    // 0x180bd4a55: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3283;

    // 0x180bd4a5c: sub rax, rcx
    rax = v5779;

    // 0x180bd4a5f: mov r13, qword ptr [rbp - 0x80]
    r13 = v4524;

    // 0x180bd4a63: mov rdi, r13
    rdi = v5791;

    // 0x180bd4a66: mov r9, qword ptr [rbp - 0x50]
    r9 = v4311;

    // 0x180bd4a6a: or rdi, r9
    rdi = v5795;

    // 0x180bd4a6d: mov r14, qword ptr [rbp - 0x10]
    r14 = v5382;

    // 0x180bd4a71: mov r8, r14
    r8 = v5804;

    // 0x180bd4a74: or r8, r10
    r8 = v5743;

    // 0x180bd4a77: mov r10, qword ptr [rbp - 0x40]
    r10 = v4464;

    // 0x180bd4a7b: or rdi, r10
    rdi = v5815;

    // 0x180bd4a7e: mov rbx, r8
    rbx = v5808;

    // 0x180bd4a81: or rbx, rdi
    rbx = v5817;

    // 0x180bd4a88: add rax, rcx
    rax = v5781;

    // 0x180bd4a92: mov rax, qword ptr [rbp - 0x68]
    rax = v3024;

    // 0x180bd4a96: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2807;

    // 0x180bd4a9d: sub rax, rcx
    rax = t163;

    // 0x180bd4aa0: mov rsi, r10
    rsi = v5815;

    // 0x180bd4aa3: or rsi, r9
    rsi = v5795;

    // 0x180bd4aaa: sub rdx, rcx
    rdx = t164;

    // 0x180bd4aad: sub rdx, rax
    rdx = v5892;

    // 0x180bd4ab4: add rdx, rax
    rdx = v5888;

    // 0x180bd4ab7: mov rax, rdx
    rax = v5912;

    // 0x180bd4aba: add rcx, rdx
    rcx = v5869;

    // 0x180bd4ac4: add rax, rcx
    rax = v5922;

    // 0x180bd4ad5: mov r10, qword ptr [rbp - 0x48]
    r10 = v2945;

    // 0x180bd4adc: mov r15, qword ptr [rbp - 0x70]
    r15 = v2820;

    // 0x180bd4ae0: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2957;

    // 0x180bd4ae7: sub r15, rcx
    r15 = t165;

    // 0x180bd4aea: add r15, rax
    r15 = t166;

    // 0x180bd4af7: add r9, r15
    r9 = t167;

    // 0x180bd4afa: mov rax, qword ptr [rbp - 0x28]
    rax = v4344;

    // 0x180bd4b0c: add rcx, r9
    rcx = v5974;

    // 0x180bd4b0f: mov rdx, rcx
    rdx = v6025;

    // 0x180bd4b1c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4591;

    // 0x180bd4b26: mov r12, rcx
    r12 = v6054;

    // 0x180bd4b2d: or rax, r12
    rax = v6014;

    // 0x180bd4b58: sub rax, rdx
    rax = t168;

    // 0x180bd4b5b: add rax, r12
    rax = v6125;

    // 0x180bd4b62: add rdx, rax
    rdx = v6033;

    // 0x180bd4b65: add rax, r9
    rax = v6021;

    // 0x180bd4b6f: add rax, rdx
    rax = v6145;

    // 0x180bd4b80: mov r12, r10
    r12 = v5963;

    // 0x180bd4b93: mov r15, qword ptr [rbp - 0x108]
    r15 = v3050;

    // 0x180bd4b9a: xor r9, r15
    r9 = t169;

    // 0x180bd4b9d: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2985;

    // 0x180bd4ba4: sub r9, rcx
    r9 = t170;

    // 0x180bd4bab: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2998;

    // 0x180bd4bb2: mov rax, rdx
    rax = v6236;

    // 0x180bd4bb5: sub rax, rcx
    rax = t171;

    // 0x180bd4bb8: sub rax, r9
    rax = v6240;

    // 0x180bd4bbf: add rax, r9
    rax = v6232;

    // 0x180bd4bc2: add rcx, rax
    rcx = v6222;

    // 0x180bd4bcc: add rax, rcx
    rax = v6268;

    // 0x180bd4bd6: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3633;

    // 0x180bd4bdd: sub rdx, rcx
    rdx = v6236;

    // 0x180bd4be4: add rdx, rcx
    rdx = v6307;

    // 0x180bd4bf9: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3536;

    // 0x180bd4c00: or rax, r10
    rax = v6353;

    // 0x180bd4c03: or rax, r8
    rax = v6355;

    // 0x180bd4c06: mov r8, qword ptr [rbp - 0x68]
    r8 = v3024;

    // 0x180bd4c0a: mov r9, qword ptr [rbp - 0x130]
    r9 = v3011;

    // 0x180bd4c11: sub r9, r8
    r9 = t172;

    // 0x180bd4c14: imul rax, r9
    rax = v6373;

    // 0x180bd4c18: add rax, r8
    rax = t173;

    // 0x180bd4c2c: imul rax, r8
    rax = t174;

    // 0x180bd4c30: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3219;

    // 0x180bd4c37: sub r8, rcx
    r8 = v6369;

    // 0x180bd4c3e: sub rax, rcx
    rax = v6406;

    // 0x180bd4c45: sub rax, rdi
    rax = v6424;

    // 0x180bd4c48: sub r8, rdi
    r8 = v6412;

    // 0x180bd4c4b: mov rdx, r14
    rdx = v5804;

    // 0x180bd4c52: add r9, rax
    r9 = v6452;

    // 0x180bd4c55: sub r8, rax
    r8 = v6442;

    // 0x180bd4c58: mov r14, qword ptr [rbp - 0x18]
    r14 = v5732;

    // 0x180bd4c60: add r8, r9
    r8 = v6456;

    // 0x180bd4c6a: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3037;

    // 0x180bd4c71: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3411;

    // 0x180bd4c78: sub r8, rcx
    r8 = v6497;

    // 0x180bd4c7f: mov rax, qword ptr [rbp - 0x28]
    rax = v4344;

    // 0x180bd4c83: sub rax, rcx
    rax = v6513;

    // 0x180bd4c86: sub rax, rsi
    rax = v6515;

    // 0x180bd4c89: mov rdi, rdx
    rdi = v6450;

    // 0x180bd4c8c: or rdi, r13
    rdi = v5791;

    // 0x180bd4c97: sub r8, rsi
    r8 = v6501;

    // 0x180bd4c9a: add rax, rdi
    rax = v6540;

    // 0x180bd4c9d: sub r8, rdi
    r8 = v6546;

    // 0x180bd4ca4: add r8, rax
    r8 = v6554;

    // 0x180bd4cae: mov rax, r15
    rax = v6213;

    // 0x180bd4cb1: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3347;

    // 0x180bd4cb8: sub rax, rdx
    rax = v6593;

    // 0x180bd4cbf: add rax, rdx
    rax = v6595;

    // 0x180bd4cd3: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3076;

    // 0x180bd4cda: sub rdx, rdi
    rdx = v6632;

    // 0x180bd4ce2: mov r9, qword ptr [rbp - 0x140]
    r9 = v3063;

    // 0x180bd4ce9: sbb r9, r8
    r9 = v6644;

    // 0x180bd4cec: mov al, byte ptr [rbp - 2]
    rax = t175;

    // 0x180bd4cef: and al, byte ptr [rbp - 1]
    rax = t176;

    // 0x180bd4cf2: and al, byte ptr [rbp - 3]
    rax = t177;

    // 0x180bd4cf5: mov ecx, eax
    rcx = t178;

    // 0x180bd4cf7: mov rax, qword ptr [rbp - 0xc0]
    rax = v2863;

    // 0x180bd4cfe: mov r15, qword ptr [rbp - 0x30]
    r15 = v3566;

    // 0x180bd4d0b: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4464;

    // 0x180bd4d11: movzx ecx, cl
    rcx = t179;

    // 0x180bd4d19: mov eax, dword ptr [rbp - 0x34]
    rax = t180;

    // 0x180bd4d1c: and al, byte ptr [rbp - 4]
    rax = t181;

    // 0x180bd4d1f: and al, r15b
    rax = t182;

    // 0x180bd4d25: mov rax, qword ptr [rbp - 0x98]
    rax = v5137;

    // 0x180bd4d30: mov rcx, r9
    rcx = v6646;

    // 0x180bd4d3a: add rdx, rcx
    rdx = v6757;

    // 0x180bd4d3d: add rax, rdi
    rax = v6630;

    // 0x180bd4d51: or r10, r14
    r10 = v6353;

    // 0x180bd4d54: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5023;

    // 0x180bd4d5b: or rcx, r10
    rcx = t183;

    // 0x180bd4d5e: mov rax, qword ptr [rbp - 0xa8]
    rax = v5124;

    // 0x180bd4d65: or rax, qword ptr [rbp - 0xa0]
    rax = t184;

    // 0x180bd4d6c: or rax, rcx
    rax = t185;

    // 0x180bd4d6f: mov rcx, rax
    rcx = v6837;

    // 0x180bd4d7c: imul rax, rcx
    rax = t186;

    // 0x180bd4d8a: add rcx, rax
    rcx = t187;

    // 0x180bd4da6: add rax, qword ptr [rbp - 0xd0]
    rax = t188;

    // 0x180bd4dad: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2792;

    // 0x180bd4db1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4344;

    // 0x180bd4db5: sub rcx, rdx
    rcx = v6887;

    // 0x180bd4db8: add rax, rcx
    rax = t189;

    // 0x180bd4dbf: add rdx, rax
    rdx = v6907;

    // 0x180bd4dc2: sub rcx, rax
    rcx = v6891;

    // 0x180bd4dd2: add rax, qword ptr [rbp - 0xb8]
    rax = t190;

    // 0x180bd4dd9: mov r8, qword ptr [rbp - 0x10]
    r8 = v5382;

    // 0x180bd4de1: add rax, rdx
    rax = v6911;

    // 0x180bd4e16: mov r9, qword ptr [rbp - 0x70]
    r9 = v2820;

    // 0x180bd4e32: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4311;

    // 0x180bd4e52: lea rdx, [rsi + rcx]
    rdx = v7045;

    // 0x180bd4e5a: sub rsi, rdx
    rsi = v7041;

    // 0x180bd4e67: add rdi, rsi
    rdi = v7061;

    // 0x180bd4e6e: sub rsi, rdi
    rsi = v7053;

    // 0x180bd4e71: add rcx, rsi
    rcx = v7045;

    // 0x180bd4e78: sub rsi, rcx
    rsi = v7075;

    // 0x180bd4e85: add r8, rsi
    r8 = v7103;

    // 0x180bd4e8c: add rax, r9
    rax = v7002;

    // 0x180bd4e8f: add rax, rdx
    rax = v7117;

    // 0x180bd4e92: add rax, rdi
    rax = v7125;

    // 0x180bd4e95: add rax, rcx
    rax = v7133;

    // 0x180bd4e98: add rax, r8
    rax = v7141;

    // 0x180bd4eac: mov r12, r11
    r12 = v5329;

    // 0x180bd4eb6: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v6981;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7012;

    // 0x180390c4e: mov rsp, r12
    rsp = v7175;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t191;
    zmm0 = t192;
    zmm0 = t193;
    zmm0 = t194;
    zmm0 = t195;
    zmm0 = t196;
    zmm0 = t197;

    // 0x180390c85: mov r12, rsp
    r12 = v7994;

    // 0x18178af89: mov rbp, rsp
    rbp = v8086;

    // 0x18178af93: mov r9, r12
    r9 = v8003;

    // 0x18178af9e: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v8047;

    // 0x18178afba: mov rcx, r11
    rcx = v8123;

    // 0x18178afc0: mov rax, rcx
    rax = v8127;

    // 0x18178afc3: mov rsi, rcx
    rsi = v8127;

    // 0x18178b01d: or r10, r13
    r10 = v8223;

    // 0x18178b020: imul rcx, r10
    rcx = v8149;

    // 0x18178b024: mov rbx, r10
    rbx = v8236;

    // 0x18178b05f: add rax, r8
    rax = v8287;

    // 0x18178b087: mov rdx, rsi
    rdx = v8137;

    // 0x18178b08a: mov rcx, rsi
    rcx = v8137;

    // 0x18178b09d: imul rsi, rbx
    rsi = v8370;

    // 0x18178b0a1: mov rax, rdi
    rax = v8110;

    // 0x18178b0be: mov rsi, rdx
    rsi = v8356;

    // 0x18178b0d1: imul rdi, rbx
    rdi = v8432;

    // 0x18178b0ef: mov rsi, rdx
    rsi = v8356;

    // 0x18178b102: imul rdi, rbx
    rdi = v8492;

    // 0x18178b121: mov rsi, rdx
    rsi = v8356;

    // 0x18178b134: imul rdi, rbx
    rdi = v8563;

    // 0x18178b156: mov rsi, rdx
    rsi = v8356;

    // 0x18178b169: imul rdi, rbx
    rdi = v8634;

    // 0x18178b170: mov rdx, rax
    rdx = v8382;

    // 0x18178b18f: mov rax, r11
    rax = v8123;

    // 0x18178b195: mov r15, r13
    r15 = v8174;

    // 0x18178b198: mov rcx, r13
    rcx = v8174;

    // 0x18178b1a7: mov rcx, r11
    rcx = v8728;

    // 0x18178b1ad: mov r13, rax
    r13 = v8699;

    // 0x18178b208: add rax, r13
    rax = v8740;

    // 0x18178b20b: mov rdi, rdx
    rdi = v8654;

    // 0x18178b211: mov rdx, rax
    rdx = v8840;

    // 0x18178b225: mov rax, r11
    rax = v8728;

    // 0x18178b236: mov r13, qword ptr [rbp - 0x40]
    r13 = v8193;

    // 0x18178b242: mov rdi, rax
    rdi = v8881;

    // 0x18178b256: add rcx, rdi
    rcx = v8959;

    // 0x18178b259: sub rcx, rbx
    rcx = v8967;

    // 0x18178b272: add r8, rax
    r8 = v8287;

    // 0x18178b286: mov rax, qword ptr [r9]
    rax = v8026;

    // 0x18178b290: mov rax, r9
    rax = v8108;

    // 0x18178b29a: mov rcx, qword ptr [r9 + 0x38]
    rcx = v5942;

    // 0x18178b2ad: mov rcx, qword ptr [r9 + 0x78]
    rcx = v6173;

    // 0x18178b2b8: mov rcx, qword ptr [r9 + 0x80]
    rcx = v6288;

    // 0x18178b2c6: mov rcx, qword ptr [r9 + 0xa0]
    rcx = v2055;

    // 0x18178b336: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8267;

    // 0x18178b354: sub r9, r8
    r9 = v9217;

    // 0x18178b357: sbb r14, r10
    r14 = v9229;

    // 0x18178b37e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8392;

    // 0x18178b3b9: add r8, rbx
    r8 = v9316;

    // 0x18178b3bc: adc r10, rdx
    r10 = v9335;

    // 0x18178b3c9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8452;

    // 0x18178b3d4: add r8, rax
    r8 = v9354;

    // 0x18178b3db: adc r10, r9
    r10 = v9362;

    // 0x18178b3f2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8356;

    // 0x18178b3f9: mov r9, rax
    r9 = v9425;

    // 0x18178b409: imul rax, qword ptr [rbp - 0x88]
    rax = v9446;

    // 0x18178b411: mov rbx, rax
    rbx = v9454;

    // 0x18178b45c: mov rdx, r11
    rdx = v9079;

    // 0x18178b474: sub rdx, rcx
    rdx = v9538;

    // 0x18178b488: add r14, rcx
    r14 = v9546;

    // 0x18178b49f: mov rcx, r9
    rcx = v9580;

    // 0x18178b4a2: mov r11, r9
    r11 = v9580;

    // 0x18178b4c9: mov r9, rcx
    r9 = v9632;

    // 0x18178b4da: mov r8, rdi
    r8 = v9133;

    // 0x18178b4dd: xor r8, rsi
    r8 = v9646;

    // 0x18178b4e4: mov rcx, r8
    rcx = v9657;

    // 0x18178b4eb: mov rax, r8
    rax = v9657;

    // 0x18178b4f2: shr rax, cl
    rax = v9672;

    // 0x18178b4f5: add r9, rdx
    r9 = v9640;

    // 0x18178b510: mov rsi, rdi
    rsi = v9133;

    // 0x18178b513: xor rsi, rdx
    rsi = v9716;

    // 0x18178b51a: mov rcx, rsi
    rcx = v9727;

    // 0x18178b521: mov r8, rsi
    r8 = v9727;

    // 0x18178b54c: mov r9, rdi
    r9 = v9133;

    // 0x18178b54f: xor r9, r8
    r9 = v9784;

    // 0x18178b556: mov rcx, r9
    rcx = v9795;

    // 0x18178b55d: mov rsi, r9
    rsi = v9795;

    // 0x18178b57b: mov r9, rdi
    r9 = v9133;

    // 0x18178b57e: xor r9, r8
    r9 = v9842;

    // 0x18178b585: mov rcx, r9
    rcx = v9853;

    // 0x18178b58c: mov r10, r9
    r10 = v9853;

    // 0x18178b5c4: lea rsi, [r14 + rbp]
    rsi = v8098;

    // 0x18178b5f7: xor rdi, r8
    rdi = v9997;

    // 0x18178b5fe: mov rcx, rdi
    rcx = v10006;

    // 0x18178b605: mov r9, rdi
    r9 = v10006;

    // 0x18178b63b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v9148;

    // 0x18178b642: mov rdi, r9
    rdi = v10085;

    // 0x18178b645: xor rdi, rdx
    rdi = v10083;

    // 0x18178b64c: mov rcx, rdi
    rcx = v10096;

    // 0x18178b653: mov rsi, rdi
    rsi = v10096;

    // 0x18178b66a: mov r8, r9
    r8 = v10085;

    // 0x18178b66d: mov r11, r9
    r11 = v10085;

    // 0x18178b670: xor r8, rdi
    r8 = v10132;

    // 0x18178b677: mov rcx, r8
    rcx = v10145;

    // 0x18178b67e: mov r9, r8
    r9 = v10145;

    // 0x18178b693: mov rbx, r12
    rbx = v8112;

    // 0x18178b69f: mov r10, qword ptr [rbp - 0xb0]
    r10 = v8804;

    // 0x18178b6b7: sub rdx, rax
    rdx = v10224;

    // 0x18178b6db: mov r14, rdi
    r14 = v10270;

    // 0x18178b6ef: mov r8, r11
    r8 = v10136;

    // 0x18178b6f2: mov r15, r11
    r15 = v10136;

    // 0x18178b6f5: xor r8, rdi
    r8 = v10285;

    // 0x18178b6fc: mov rcx, r8
    rcx = v10298;

    // 0x18178b703: mov r9, r8
    r9 = v10298;

    // 0x18178b717: mov r11, qword ptr [rbp - 0xb8]
    r11 = v9135;

    // 0x18178b71e: mov r12, qword ptr [rbp - 0x80]
    r12 = v8512;

    // 0x18178b74f: mov r8, r15
    r8 = v10289;

    // 0x18178b752: xor r8, rdi
    r8 = v10378;

    // 0x18178b759: mov rcx, r8
    rcx = v10389;

    // 0x18178b760: mov r9, r8
    r9 = v10389;

    // 0x18178b774: mov r13, qword ptr [rbp - 0x20]
    r13 = v8728;

    // 0x18178b778: mov r12, qword ptr [rbp - 0x10]
    r12 = v8594;

    // 0x18178b7b6: mov r9, r15
    r9 = v10289;

    // 0x18178b7b9: xor r9, rdi
    r9 = v10497;

    // 0x18178b7c0: mov rcx, r9
    rcx = v10508;

    // 0x18178b7c7: mov r10, r9
    r10 = v10508;

    // 0x18178b7db: add rdx, rax
    rdx = v10079;

    // 0x18178b7de: sub r10, rdx
    r10 = v10548;

    // 0x18178b7f5: mov r8, rax
    r8 = v10583;

    // 0x18178b806: mov r12, qword ptr [rbp - 0xa8]
    r12 = v9105;

    // 0x18178b80d: mov rdi, r12
    rdi = v10605;

    // 0x18178b810: xor rdi, rsi
    rdi = t198;

    // 0x18178b813: imul rdi, rsi
    rdi = t199;

    // 0x18178b817: mov rcx, rdi
    rcx = v10616;

    // 0x18178b81a: shr rcx, 0x3c
    rcx = t200;

    // 0x18178b81e: mov rax, rdi
    rax = v10616;

    // 0x18178b821: shr rax, 0x20
    rax = t201;

    // 0x18178b825: shr rax, cl
    rax = t202;

    // 0x18178b82c: add r14, rdx
    r14 = v10555;

    // 0x18178b82f: xor rax, rdi
    rax = t203;

    // 0x18178b832: imul rax, rsi
    rax = t204;

    // 0x18178b840: mov rsi, r12
    rsi = v10605;

    // 0x18178b843: mov r8, r12
    r8 = v10605;

    // 0x18178b846: xor rsi, rdx
    rsi = t205;

    // 0x18178b849: imul rsi, rdx
    rsi = t206;

    // 0x18178b84d: mov rcx, rsi
    rcx = v10681;

    // 0x18178b850: shr rcx, 0x3c
    rcx = t207;

    // 0x18178b854: mov rdi, rsi
    rdi = v10681;

    // 0x18178b857: shr rdi, 0x20
    rdi = t208;

    // 0x18178b85b: shr rdi, cl
    rdi = t209;

    // 0x18178b85e: xor rdi, rsi
    rdi = t210;

    // 0x18178b861: imul rdi, rdx
    rdi = t211;

    // 0x18178b865: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8193;

    // 0x18178b875: sub r12, r14
    r12 = v10730;

    // 0x18178b886: xor rdi, rax
    rdi = t212;

    // 0x18178b896: sete r9b
    r9 = t213;

    // 0x18178b8a8: mov rbx, r8
    rbx = v10672;

    // 0x18178b8ab: mov rsi, r8
    rsi = v10672;

    // 0x18178b8ae: xor rsi, rdx
    rsi = t214;

    // 0x18178b8b1: imul rsi, rdx
    rsi = t215;

    // 0x18178b8b5: mov rcx, rsi
    rcx = v10793;

    // 0x18178b8b8: shr rcx, 0x3c
    rcx = t216;

    // 0x18178b8bc: mov rdi, rsi
    rdi = v10793;

    // 0x18178b8bf: shr rdi, 0x20
    rdi = t217;

    // 0x18178b8c3: shr rdi, cl
    rdi = t218;

    // 0x18178b8d0: mov r8, qword ptr [rbp - 0xe8]
    r8 = v8686;

    // 0x18178b8d7: mov r10, qword ptr [rbp - 0x60]
    r10 = v8667;

    // 0x18178b8df: xor rdi, rsi
    rdi = t219;

    // 0x18178b8e2: imul rdi, rdx
    rdi = t220;

    // 0x18178b8e6: xor rdi, rax
    rdi = t221;

    // 0x18178b8f6: sete r8b
    r8 = t222;

    // 0x18178b908: mov rsi, rbx
    rsi = v10782;

    // 0x18178b90b: mov r11, rbx
    r11 = v10782;

    // 0x18178b90e: xor rsi, rdx
    rsi = t223;

    // 0x18178b911: imul rsi, rdx
    rsi = t224;

    // 0x18178b915: mov rcx, rsi
    rcx = v10886;

    // 0x18178b918: shr rcx, 0x3c
    rcx = t225;

    // 0x18178b91c: mov rdi, rsi
    rdi = v10886;

    // 0x18178b91f: shr rdi, 0x20
    rdi = t226;

    // 0x18178b923: shr rdi, cl
    rdi = t227;

    // 0x18178b926: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8713;

    // 0x18178b93c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8742;

    // 0x18178b944: xor rdi, rsi
    rdi = t228;

    // 0x18178b947: imul rdi, rdx
    rdi = t229;

    // 0x18178b94b: xor rdi, rax
    rdi = t230;

    // 0x18178b95b: sete bl
    rbx = t231;

    // 0x18178b96b: mov rsi, r11
    rsi = v10877;

    // 0x18178b96e: xor rsi, rdx
    rsi = t232;

    // 0x18178b971: imul rsi, rdx
    rsi = t233;

    // 0x18178b975: mov rcx, rsi
    rcx = v10986;

    // 0x18178b978: shr rcx, 0x3c
    rcx = t234;

    // 0x18178b97c: mov rdi, rsi
    rdi = v10986;

    // 0x18178b97f: shr rdi, 0x20
    rdi = t235;

    // 0x18178b983: shr rdi, cl
    rdi = t236;

    // 0x18178b986: xor rdi, rsi
    rdi = t237;

    // 0x18178b989: imul rdi, rdx
    rdi = t238;

    // 0x18178b98d: xor rdi, rax
    rdi = t239;

    // 0x18178b994: mov rax, rdi
    rax = v11026;

    // 0x18178b997: sub rax, r14
    rax = v11044;

    // 0x18178b99a: sub rax, r12
    rax = v11046;

    // 0x18178b9a7: add r10, rax
    r10 = t240;

    // 0x18178b9b4: mov r11, r13
    r11 = v10420;

    // 0x18178b9b7: mov rdi, r13
    rdi = v10420;

    // 0x18178b9ba: xor rdi, rsi
    rdi = v11072;

    // 0x18178b9c1: mov rcx, rdi
    rcx = v11085;

    // 0x18178b9c8: mov rdx, rdi
    rdx = v11085;

    // 0x18178b9dc: xor r13, r15
    r13 = v11114;

    // 0x18178b9e3: mov rcx, r13
    rcx = v11123;

    // 0x18178b9ea: mov rax, r13
    rax = v11123;

    // 0x18178ba02: mov ecx, r8d
    rcx = t241;

    // 0x18178ba05: and cl, r9b
    rcx = t242;

    // 0x18178ba08: and cl, bl
    rcx = t243;

    // 0x18178ba0a: movzx ecx, cl
    rcx = t244;

    // 0x18178ba18: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8112;

    // 0x18178ba27: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8709;

    // 0x18178ba35: add rsi, r14
    rsi = v10649;

    // 0x18178ba42: sub rdi, rsi
    rdi = v11251;

    // 0x18178ba60: mov rax, qword ptr [rbp - 0x28]
    rax = v8840;

    // 0x18178ba64: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8912;

    // 0x18178ba68: lea r8, [rax + rcx]
    r8 = v11295;

    // 0x18178ba8a: mov r9, r11
    r9 = v11074;

    // 0x18178ba8d: mov rax, r11
    rax = v11074;

    // 0x18178ba90: xor rax, r15
    rax = v11311;

    // 0x18178ba97: mov rcx, rax
    rcx = v11324;

    // 0x18178ba9e: mov r13, rax
    r13 = v11324;

    // 0x18178baa8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8983;

    // 0x18178bada: mov r8, r9
    r8 = v11313;

    // 0x18178badd: xor r8, rax
    r8 = v11408;

    // 0x18178bae4: mov rcx, r8
    rcx = v11419;

    // 0x18178baeb: mov r15, r8
    r15 = v11419;

    // 0x18178baff: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9471;

    // 0x18178bb03: mov r13, qword ptr [rbp - 0x118]
    r13 = v9918;

    // 0x18178bb0e: mov rcx, qword ptr [rbp - 0x128]
    rcx = v9686;

    // 0x18178bb15: mov rbx, qword ptr [rbp - 0x120]
    rbx = v9939;

    // 0x18178bb1c: mov r13, qword ptr [rbp - 0x110]
    r13 = v9966;

    // 0x18178bb51: xor r9, rax
    r9 = v11516;

    // 0x18178bb58: mov rcx, r9
    rcx = v11525;

    // 0x18178bb5f: mov rbx, r9
    rbx = v11525;

    // 0x18178bb73: sub rbx, r14
    rbx = v11565;

    // 0x18178bb76: sub rbx, r12
    rbx = v11572;

    // 0x18178bb79: sub rbx, r10
    rbx = v11580;

    // 0x18178bb7c: sub rbx, rdi
    rbx = v11588;

    // 0x18178bb8c: add rsi, qword ptr [rbp - 0xf0]
    rsi = v9040;

    // 0x18178bb93: add rsi, rdi
    rsi = v11614;

    // 0x18178bbbd: add rdx, rax
    rdx = v11632;

    // 0x18178bbc0: mov r11, rdx
    r11 = v11678;

    // 0x18178bbcc: mov r10, qword ptr [rbp - 0x70]
    r10 = v9066;

    // 0x18178bbd0: mov ecx, r10d
    rcx = t245;

    // 0x18178bbd3: and ecx, edx
    rcx = t246;

    // 0x18178bbd5: add ecx, ecx
    rcx = t247;

    // 0x18178bbd7: mov rax, r10
    rax = v11701;

    // 0x18178bbda: and rax, 0xfffffffffff00000
    rax = t248;

    // 0x18178bbe0: lea r8, [rcx + rax*2]
    r8 = t249;

    // 0x18178bbee: and rdi, r8
    rdi = t250;

    // 0x18178bbf1: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v9105;

    // 0x18178bbf8: lea rax, [r8 + rbx]
    rax = t251;

    // 0x18178bbfc: and r8, rbx
    r8 = t252;

    // 0x18178bbff: mov rsi, rax
    rsi = v11745;

    // 0x18178bc02: sub rax, r8
    rax = t253;

    // 0x18178bc05: mov r8, r10
    r8 = v11701;

    // 0x18178bc08: shr r8, 0x28
    r8 = t254;

    // 0x18178bc0c: and r8d, edx
    r8 = t255;

    // 0x18178bc0f: shr r10, 0x27
    r10 = t256;

    // 0x18178bc13: mov edx, r10d
    rdx = t257;

    // 0x18178bc16: and edx, 1
    rdx = t258;

    // 0x18178bc19: lea edx, [rdx + r8*2]
    rdx = t259;

    // 0x18178bc1d: and r10d, 0x1e00000
    r10 = t260;

    // 0x18178bc24: or r10d, edx
    r10 = t261;

    // 0x18178bc31: mov r9, rbx
    r9 = v11743;

    // 0x18178bc34: mov r8, rbx
    r8 = v11743;

    // 0x18178bc37: and r8, rdx
    r8 = t262;

    // 0x18178bc3a: and rsi, rdx
    rsi = t263;

    // 0x18178bc3d: shr r9, 0x28
    r9 = t264;

    // 0x18178bc44: adc r10d, 0
    r10 = t265;

    // 0x18178bc48: mov ecx, r10d
    rcx = t265;

    // 0x18178bc4b: and ecx, r9d
    rcx = t266;

    // 0x18178bc51: adc r10d, r9d
    r10 = t267;

    // 0x18178bc54: and rax, rdx
    rax = t268;

    // 0x18178bc5a: sbb r10d, ecx
    r10 = t269;

    // 0x18178bc5d: shl r10, 0x28
    r10 = t270;

    // 0x18178bc61: or r10, rax
    r10 = t271;

    // 0x18178bc71: or r14, qword ptr [rbp - 0x30]
    r14 = v11261;

    // 0x18178bc75: mov rcx, qword ptr [rbp - 0x158]
    rcx = v8223;

    // 0x18178bc7c: or rcx, rsi
    rcx = v11956;

    // 0x18178bc7f: mov r13, qword ptr [rbp - 0x18]
    r13 = v11195;

    // 0x18178bc83: or rcx, r13
    rcx = v11958;

    // 0x18178bc86: or rcx, r14
    rcx = v11967;

    // 0x18178bc89: mov r8, qword ptr [rbp - 0x20]
    r8 = v8728;

    // 0x18178bc8d: mov rsi, r8
    rsi = v11981;

    // 0x18178bc90: sub rsi, r10
    rsi = t272;

    // 0x18178bc93: imul rsi, rcx
    rsi = v11985;

    // 0x18178bc97: add rsi, r10
    rsi = t273;

    // 0x18178bc9a: mov r12, qword ptr [rbp - 0x140]
    r12 = v8108;

    // 0x18178bcb4: mov r15, qword ptr [rbp - 0xd8]
    r15 = v9092;

    // 0x18178bcbb: and rdi, r15
    rdi = t274;

    // 0x18178bcbe: add rdi, rdi
    rdi = t275;

    // 0x18178bccb: add rsi, r15
    rsi = t276;

    // 0x18178bcce: mov r9, rsi
    r9 = v12050;

    // 0x18178bcd1: sub rsi, rdi
    rsi = t277;

    // 0x18178bcd4: mov rdi, r15
    rdi = v12031;

    // 0x18178bcd7: sub rdi, r8
    rdi = v12068;

    // 0x18178bcda: mov rcx, r8
    rcx = v11981;

    // 0x18178bce9: mov rax, qword ptr [rbp - 0x10]
    rax = v10583;

    // 0x18178bced: or rbx, rax
    rbx = v12089;

    // 0x18178bcf0: mov r8, rbx
    r8 = v12098;

    // 0x18178bcf3: imul r8, rdi
    r8 = v12070;

    // 0x18178bcf7: mov rax, r15
    rax = v12031;

    // 0x18178bcfa: and rax, rdx
    rax = t278;

    // 0x18178bcfd: and r9, rdx
    r9 = t279;

    // 0x18178bd00: mov r11, r15
    r11 = v12031;

    // 0x18178bd03: shr r11, 0x28
    r11 = t280;

    // 0x18178bd07: shr r15, 0x27
    r15 = t281;

    // 0x18178bd0b: and r15d, 0x78e38d
    r15 = t282;

    // 0x18178bd15: adc r11d, 0
    r11 = t283;

    // 0x18178bd19: and rsi, rdx
    rsi = t284;

    // 0x18178bd1f: sbb r11d, r15d
    r11 = t285;

    // 0x18178bd22: add r11d, 0xffbc71c6
    r11 = t286;

    // 0x18178bd29: shl r11, 0x28
    r11 = t287;

    // 0x18178bd2d: mov rax, rcx
    rax = v12078;

    // 0x18178bd30: add rax, r8
    rax = v12107;

    // 0x18178bd33: sub rsi, rax
    rsi = t288;

    // 0x18178bd36: mov r9, rax
    r9 = v12210;

    // 0x18178bd39: add rsi, r11
    rsi = t289;

    // 0x18178bd3c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v10740;

    // 0x18178bd47: add r8, rsi
    r8 = v12107;

    // 0x18178bd4a: sub rdi, r8
    rdi = t290;

    // 0x18178bd57: mov r10, qword ptr [rbp - 0xc8]
    r10 = v8112;

    // 0x18178bd6e: mov rax, qword ptr [rbp - 0xb8]
    rax = v9135;

    // 0x18178bd75: xor r8, rax
    r8 = v12271;

    // 0x18178bd78: sub r8, r9
    r8 = t291;

    // 0x18178bd7b: sub r8, rsi
    r8 = v12288;

    // 0x18178bd7e: add rsi, r9
    rsi = v12226;

    // 0x18178bd85: sub r8, rdi
    r8 = v12296;

    // 0x18178bd88: add rsi, rdi
    rsi = v12304;

    // 0x18178bd8f: add rsi, r8
    rsi = v12324;

    // 0x18178bda1: mov r13, r10
    r13 = v12260;

    // 0x18178bdb1: mov r15, qword ptr [rbp - 0xc0]
    r15 = v8382;

    // 0x18178bddc: xor rdi, rax
    rdi = v12397;

    // 0x18178bddf: mov rax, qword ptr [rbp - 0xa8]
    rax = v9105;

    // 0x18178bde6: sub rax, rdi
    rax = t292;

    // 0x18178bde9: mov r9, rbx
    r9 = v12098;

    // 0x18178bdec: imul r9, rax
    r9 = v12425;

    // 0x18178bdf0: mov r10, r8
    r10 = v12378;

    // 0x18178bdf6: sub r10, r9
    r10 = t293;

    // 0x18178bdfd: mov rdx, rcx
    rdx = v12236;

    // 0x18178be00: lea r11, [r9 + rdi]
    r11 = t294;

    // 0x18178be04: add r9, r10
    r9 = v12435;

    // 0x18178be07: sub rax, r9
    rax = t295;

    // 0x18178be17: sub r9, r11
    r9 = t296;

    // 0x18178be1a: add r11, r10
    r11 = v12463;

    // 0x18178be1d: sub r9, r10
    r9 = v12490;

    // 0x18178be20: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11195;

    // 0x18178be28: add r11, rax
    r11 = v12498;

    // 0x18178be2b: sub r9, rax
    r9 = v12506;

    // 0x18178be38: add r10, r9
    r10 = t297;

    // 0x18178be3f: add r10, r11
    r10 = v12520;

    // 0x18178be4a: mov r10, qword ptr [rbp - 0x148]
    r10 = v9118;

    // 0x18178be51: mov r11, qword ptr [rbp - 0x150]
    r11 = v9161;

    // 0x18178be58: sub r10, r11
    r10 = v12569;

    // 0x18178be5b: mov r9, qword ptr [rbp - 0x38]
    r9 = v10206;

    // 0x18178be5f: or r9, rdx
    r9 = v12461;

    // 0x18178be62: or r9, rcx
    r9 = v12514;

    // 0x18178be65: or r9, r14
    r9 = v11949;

    // 0x18178be68: or r9, qword ptr [rbp - 0x10]
    r9 = v10583;

    // 0x18178be70: add r9, r11
    r9 = v12571;

    // 0x18178be7b: mov r10, qword ptr [rbp - 0xe8]
    r10 = v8686;

    // 0x18178be82: sub r8, r10
    r8 = v12378;

    // 0x18178be89: mov r11, rdx
    r11 = v12461;

    // 0x18178be9a: sub r9, r10
    r9 = v12652;

    // 0x18178be9d: mov r15, r10
    r15 = v12634;

    // 0x18178bea0: sub r9, r8
    r9 = v12656;

    // 0x18178beb4: add r10, r8
    r10 = v12644;

    // 0x18178beb7: add r15, r10
    r15 = v12688;

    // 0x18178bec1: add r10, r15
    r10 = v12696;

    // 0x18178becc: mov rax, qword ptr [rbp - 0xb8]
    rax = v9135;

    // 0x18178bed6: mov r8, rbx
    r8 = v12098;

    // 0x18178bed9: imul r8, rax
    r8 = v12737;

    // 0x18178bedd: mov r9, rcx
    r9 = v12514;

    // 0x18178bee0: mov rdx, rcx
    rdx = v12514;

    // 0x18178bee3: or r9, r11
    r9 = v12648;

    // 0x18178bee6: mov r10, qword ptr [rbp - 0xd8]
    r10 = v9092;

    // 0x18178beed: sub r10, rdi
    r10 = t298;

    // 0x18178bef0: sub r10, r8
    r10 = t299;

    // 0x18178befa: mov r9, rax
    r9 = v12737;

    // 0x18178bf00: add rdi, r10
    rdi = v12780;

    // 0x18178bf03: sub r9, r10
    r9 = v12794;

    // 0x18178bf0a: add r9, rdi
    r9 = v12802;

    // 0x18178bf0d: mov rdi, r9
    rdi = v12822;

    // 0x18178bf10: mov r10, qword ptr [rbp - 0x170]
    r10 = v8998;

    // 0x18178bf17: mov r9, qword ptr [rbp - 0x160]
    r9 = v9197;

    // 0x18178bf1e: sub r9, r10
    r9 = v12834;

    // 0x18178bf21: mov r15, qword ptr [rbp - 0x168]
    r15 = v9019;

    // 0x18178bf32: sbb rax, r15
    rax = v12846;

    // 0x18178bf74: add r8, r10
    r8 = v12832;

    // 0x18178bf8a: mov r15, qword ptr [rbp - 0xd0]
    r15 = v9148;

    // 0x18178bfa1: imul r15, rbx
    r15 = v12977;

    // 0x18178bfa8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9580;

    // 0x18178bfd5: add rsi, rax
    rsi = v12989;

    // 0x18178bfe8: mov rcx, qword ptr [rbp - 0x138]
    rcx = v10919;

    // 0x18178bff6: mov r9, rdx
    r9 = v12753;

    // 0x18178bff9: sub rcx, r10
    rcx = v13055;

    // 0x18178c003: mov rsi, r15
    rsi = v12985;

    // 0x18178c00a: add rsi, rax
    rsi = v13023;

    // 0x18178c00d: add rsi, r10
    rsi = v13063;

    // 0x18178c010: add rsi, rcx
    rsi = v13085;

    // 0x18178c01b: mov al, byte ptr [rbp - 2]
    rax = t231;

    // 0x18178c01e: and al, byte ptr [rbp - 3]
    rax = t300;

    // 0x18178c021: and al, byte ptr [rbp - 4]
    rax = t301;

    // 0x18178c024: mov ecx, eax
    rcx = t302;

    // 0x18178c026: mov rax, qword ptr [rbp - 0x40]
    rax = v8193;

    // 0x18178c02d: movzx esi, cl
    rsi = t303;

    // 0x18178c041: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10270;

    // 0x18178c04a: mov rax, qword ptr [rbp - 0xe0]
    rax = v8774;

    // 0x18178c051: or rax, qword ptr [rbp - 0x70]
    rax = v13200;

    // 0x18178c055: or rax, r13
    rax = v13202;

    // 0x18178c058: or rax, rsi
    rax = v13209;

    // 0x18178c05b: or rax, rdi
    rax = v13216;

    // 0x18178c05e: or rax, rcx
    rax = v13223;

    // 0x18178c061: mov rcx, qword ptr [rbp - 0x188]
    rcx = v8328;

    // 0x18178c06c: mul qword ptr [rbp - 0x190]
    rax = v8307;

    // 0x18178c073: add rdx, rcx
    rdx = v13239;

    // 0x18178c0a5: add rax, qword ptr [rbp - 0x60]
    rax = t304;

    // 0x18178c0b1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10583;

    // 0x18178c0b5: or rdi, qword ptr [rbp - 0x38]
    rdi = v10206;

    // 0x18178c0df: add rcx, rdi
    rcx = v13344;

    // 0x18178c0e6: sub rdi, rcx
    rdi = v13340;

    // 0x18178c0f3: add rdx, rdi
    rdx = v13366;

    // 0x18178c0fa: sub rdi, rdx
    rdi = v13358;

    // 0x18178c107: add rsi, rdi
    rsi = v13388;

    // 0x18178c10f: sub rdi, rsi
    rdi = v13380;

    // 0x18178c112: mov r8, rdi
    r8 = v13402;

    // 0x18178c11f: add rdi, r8
    rdi = v13412;

    // 0x18178c127: add rax, qword ptr [rbp - 0x178]
    rax = v9079;

    // 0x18178c12e: add rax, rcx
    rax = v13426;

    // 0x18178c131: add rax, rdx
    rax = v13434;

    // 0x18178c134: add rax, rsi
    rax = v13442;

    // 0x18178c137: add rax, rdi
    rax = v13450;

    // 0x18178c152: pop rbp
    rbp = v7185;

    // 0x1803dca20: mov rsp, r12
    rsp = v12005;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11997;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5942;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12336;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12550;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12615;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = 0x0;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6385;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12716;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12830;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13115;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803dca30: ret
    rsp = 0x7fff001ff0f0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t305;
    *(uint8_t*)0x7fff001fee4e = t306;
    *(uint8_t*)0x7fff001fee4d = t307;
    *(uint8_t*)0x7fff001fee4c = t308;
    *(uint8_t*)0x7fff001fee4b = t309;
    *(uint8_t*)0x7fff001fee4a = t310;
    *(uint8_t*)0x7fff001fee49 = t311;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t312;
    *(uint8_t*)0x7fff001fee7e = t313;
    *(uint8_t*)0x7fff001fee7d = t314;
    *(uint8_t*)0x7fff001fee7c = t315;
    *(uint8_t*)0x7fff001fee7b = t316;
    *(uint8_t*)0x7fff001fee7a = t317;
    *(uint8_t*)0x7fff001fee79 = t318;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t319;
    *(uint8_t*)0x7fff001fee26 = t320;
    *(uint8_t*)0x7fff001fee25 = t321;
    *(uint8_t*)0x7fff001fee24 = t322;
    *(uint8_t*)0x7fff001fee23 = t323;
    *(uint8_t*)0x7fff001fee22 = t324;
    *(uint8_t*)0x7fff001fee21 = t325;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t326;
    *(uint8_t*)0x7fff001feebe = t327;
    *(uint8_t*)0x7fff001feebd = t328;
    *(uint8_t*)0x7fff001feebc = t329;
    *(uint8_t*)0x7fff001feebb = t330;
    *(uint8_t*)0x7fff001feeba = t331;
    *(uint8_t*)0x7fff001feeb9 = t332;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t333;
    *(uint8_t*)0x7fff001feec6 = t334;
    *(uint8_t*)0x7fff001feec5 = t335;
    *(uint8_t*)0x7fff001feec4 = t336;
    *(uint8_t*)0x7fff001feec3 = t337;
    *(uint8_t*)0x7fff001feec2 = t338;
    *(uint8_t*)0x7fff001feec1 = t339;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t340;
    *(uint8_t*)0x7fff001feee6 = t341;
    *(uint8_t*)0x7fff001feee5 = t342;
    *(uint8_t*)0x7fff001feee4 = t343;
    *(uint8_t*)0x7fff001feee3 = t344;
    *(uint8_t*)0x7fff001feee2 = t345;
    *(uint8_t*)0x7fff001feee1 = t346;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t347;
    *(uint8_t*)0x7fff001feefe = t348;
    *(uint8_t*)0x7fff001feefd = t349;
    *(uint8_t*)0x7fff001feefc = t350;
    *(uint8_t*)0x7fff001feefb = t351;
    *(uint8_t*)0x7fff001feefa = t352;
    *(uint8_t*)0x7fff001feef9 = t353;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t354;
    *(uint8_t*)0x7fff001fef0e = t355;
    *(uint8_t*)0x7fff001fef0d = t356;
    *(uint8_t*)0x7fff001fef0c = t357;
    *(uint8_t*)0x7fff001fef0b = t358;
    *(uint8_t*)0x7fff001fef0a = t359;
    *(uint8_t*)0x7fff001fef09 = t360;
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
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t361;
    *(uint8_t*)0x7fff001fef36 = t362;
    *(uint8_t*)0x7fff001fef35 = t363;
    *(uint8_t*)0x7fff001fef34 = t364;
    *(uint8_t*)0x7fff001fef33 = t365;
    *(uint8_t*)0x7fff001fef32 = t366;
    *(uint8_t*)0x7fff001fef31 = t367;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t368;
    *(uint8_t*)0x7fff001fef66 = t369;
    *(uint8_t*)0x7fff001fef65 = t370;
    *(uint8_t*)0x7fff001fef64 = t371;
    *(uint8_t*)0x7fff001fef63 = t372;
    *(uint8_t*)0x7fff001fef62 = t373;
    *(uint8_t*)0x7fff001fef61 = t374;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t375;
    *(uint8_t*)0x7fff001fef7e = t376;
    *(uint8_t*)0x7fff001fef7d = t377;
    *(uint8_t*)0x7fff001fef7c = t378;
    *(uint8_t*)0x7fff001fef7b = t379;
    *(uint8_t*)0x7fff001fef7a = t380;
    *(uint8_t*)0x7fff001fef79 = t381;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t382;
    *(uint8_t*)0x7fff001fefbe = t383;
    *(uint8_t*)0x7fff001fefbd = t384;
    *(uint8_t*)0x7fff001fefbc = t385;
    *(uint8_t*)0x7fff001fefbb = t386;
    *(uint8_t*)0x7fff001fefba = t387;
    *(uint8_t*)0x7fff001fefb9 = t388;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803ec9f1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d9ea49: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d9ea5a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180bd4068: push rbp
    *(uint8_t*)0x7fff001fee37 = t382;
    *(uint8_t*)0x7fff001fee36 = t383;
    *(uint8_t*)0x7fff001fee35 = t384;
    *(uint8_t*)0x7fff001fee34 = t385;
    *(uint8_t*)0x7fff001fee33 = t386;
    *(uint8_t*)0x7fff001fee32 = t387;
    *(uint8_t*)0x7fff001fee31 = t388;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180bd4077: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x180bd4085: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t389;
    *(uint8_t*)0x7fff001fed3e = t390;
    *(uint8_t*)0x7fff001fed3d = t391;
    *(uint8_t*)0x7fff001fed3c = t392;
    *(uint8_t*)0x7fff001fed3b = t393;
    *(uint8_t*)0x7fff001fed3a = t394;
    *(uint8_t*)0x7fff001fed39 = t395;
    *(uint64_t*)0x7fff001fed38 = v2807;

    // 0x180bd4091: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2820;

    // 0x180bd40bf: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xff9cf26a46ebe6c4;

    // 0x180bd412c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t396;
    *(uint8_t*)0x7fff001fed4e = t397;
    *(uint8_t*)0x7fff001fed4d = t398;
    *(uint8_t*)0x7fff001fed4c = t399;
    *(uint8_t*)0x7fff001fed4b = t400;
    *(uint8_t*)0x7fff001fed4a = t401;
    *(uint8_t*)0x7fff001fed49 = t402;
    *(uint64_t*)0x7fff001fed48 = v2957;

    // 0x180bd413c: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t403;
    *(uint8_t*)0x7fff001fee26 = t404;
    *(uint8_t*)0x7fff001fee25 = t405;
    *(uint8_t*)0x7fff001fee24 = t406;
    *(uint8_t*)0x7fff001fee23 = t407;
    *(uint8_t*)0x7fff001fee22 = t408;
    *(uint8_t*)0x7fff001fee21 = t409;
    *(uint64_t*)0x7fff001fee20 = v2970;

    // 0x180bd4148: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t410;
    *(uint8_t*)0x7fff001fed26 = t411;
    *(uint8_t*)0x7fff001fed25 = t412;
    *(uint8_t*)0x7fff001fed24 = t413;
    *(uint8_t*)0x7fff001fed23 = t414;
    *(uint8_t*)0x7fff001fed22 = t415;
    *(uint8_t*)0x7fff001fed21 = t416;
    *(uint64_t*)0x7fff001fed20 = v2985;

    // 0x180bd4157: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t417;
    *(uint8_t*)0x7fff001fed1e = t418;
    *(uint8_t*)0x7fff001fed1d = t419;
    *(uint8_t*)0x7fff001fed1c = t420;
    *(uint8_t*)0x7fff001fed1b = t421;
    *(uint8_t*)0x7fff001fed1a = t422;
    *(uint8_t*)0x7fff001fed19 = t423;
    *(uint64_t*)0x7fff001fed18 = v2998;

    // 0x180bd4166: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t424;
    *(uint8_t*)0x7fff001fed06 = t425;
    *(uint8_t*)0x7fff001fed05 = t426;
    *(uint8_t*)0x7fff001fed04 = t427;
    *(uint8_t*)0x7fff001fed03 = t428;
    *(uint8_t*)0x7fff001fed02 = t429;
    *(uint8_t*)0x7fff001fed01 = t430;
    *(uint64_t*)0x7fff001fed00 = v3011;

    // 0x180bd4175: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t431;
    *(uint8_t*)0x7fff001fedce = t432;
    *(uint8_t*)0x7fff001fedcd = t433;
    *(uint8_t*)0x7fff001fedcc = t434;
    *(uint8_t*)0x7fff001fedcb = t435;
    *(uint8_t*)0x7fff001fedca = t436;
    *(uint8_t*)0x7fff001fedc9 = t437;
    *(uint64_t*)0x7fff001fedc8 = v3024;

    // 0x180bd4181: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v3037;

    // 0x180bd4190: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t438;
    *(uint8_t*)0x7fff001fed2e = t439;
    *(uint8_t*)0x7fff001fed2d = t440;
    *(uint8_t*)0x7fff001fed2c = t441;
    *(uint8_t*)0x7fff001fed2b = t442;
    *(uint8_t*)0x7fff001fed2a = t443;
    *(uint8_t*)0x7fff001fed29 = t444;
    *(uint64_t*)0x7fff001fed28 = v3050;

    // 0x180bd419f: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3063;

    // 0x180bd41ae: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3076;

    // 0x180bd41bd: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3089;

    // 0x180bd41ce: mov qword ptr [rsi + rdx], r8
    *(uint64_t*)0x7fff001ff098 = v2928;

    // 0x180bd4243: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3219;

    // 0x180bd4282: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3283;

    // 0x180bd42c1: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3347;

    // 0x180bd4300: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3411;

    // 0x180bd4349: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2945;

    // 0x180bd4371: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xb032127f2ebe933f;

    // 0x180bd4378: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3536;

    // 0x180bd438c: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xb032127f2ebe9340;

    // 0x180bd4393: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3566;

    // 0x180bd4461: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3633;

    // 0x180bd44db: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4fc54e81e72178e6;

    // 0x180bd459a: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t445;
    *(uint8_t*)0x7fff001fedbe = t446;
    *(uint8_t*)0x7fff001fedbd = t447;
    *(uint8_t*)0x7fff001fedbc = t448;
    *(uint8_t*)0x7fff001fedbb = t449;
    *(uint8_t*)0x7fff001fedba = t450;
    *(uint8_t*)0x7fff001fedb9 = t451;
    *(uint64_t*)0x7fff001fedb8 = v4003;

    // 0x180bd45d0: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2863;

    // 0x180bd45f7: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4311;

    // 0x180bd4642: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t452;
    *(uint8_t*)0x7fff001fed66 = t453;
    *(uint8_t*)0x7fff001fed65 = t454;
    *(uint8_t*)0x7fff001fed64 = t455;
    *(uint8_t*)0x7fff001fed63 = t456;
    *(uint8_t*)0x7fff001fed62 = t457;
    *(uint8_t*)0x7fff001fed61 = t458;
    *(uint64_t*)0x7fff001fed60 = v4397;

    // 0x180bd4650: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4417;

    // 0x180bd466d: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4464;

    // 0x180bd4675: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4482;

    // 0x180bd4692: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4524;

    // 0x180bd469d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4537;

    // 0x180bd46b0: lea esi, [rdi + r10]
    *(bytes<0>*)<sym> = t459;

    // 0x180bd46b4: and esi, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x180bd46b9: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4344;

    // 0x180bd46c7: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4591;

    // 0x180bd46df: cmp r14d, esi
    *(bytes<0>*)<sym> = t461;

    // 0x180bd46e5: add ecx, eax
    *(bytes<0>*)<sym> = t462;

    // 0x180bd46f5: and r13d, ebx
    *(bytes<0>*)<sym> = t463;

    // 0x180bd46ff: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4685;

    // 0x180bd470a: add edi, edx
    *(bytes<0>*)<sym> = t464;

    // 0x180bd470f: cmp r11d, r13d
    *(bytes<0>*)<sym> = t465;

    // 0x180bd4719: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t463;

    // 0x180bd4723: and r11d, eax
    *(bytes<0>*)<sym> = t466;

    // 0x180bd4726: or r11d, r14d
    *(bytes<0>*)<sym> = t467;

    // 0x180bd4729: add r11d, edi
    *(bytes<0>*)<sym> = t468;

    // 0x180bd479e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t469;
    *(uint8_t*)0x7fff001fed7e = t470;
    *(uint8_t*)0x7fff001fed7d = t471;
    *(uint8_t*)0x7fff001fed7c = t472;
    *(uint8_t*)0x7fff001fed7b = t473;
    *(uint8_t*)0x7fff001fed7a = t474;
    *(uint8_t*)0x7fff001fed79 = t475;
    *(uint64_t*)0x7fff001fed78 = v4904;

    // 0x180bd47f3: cmp r13, rcx
    *(bytes<0>*)<sym> = t476;

    // 0x180bd47f9: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v5023;

    // 0x180bd4804: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = t477;
    *(uint8_t*)0x7fff001fee2c = t477;

    // 0x180bd4846: cmp r13, rcx
    *(bytes<0>*)<sym> = t478;

    // 0x180bd484c: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v5124;

    // 0x180bd4857: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v5137;

    // 0x180bd488a: mov r13d, r10d
    *(bytes<0>*)<sym> = t479;

    // 0x180bd48a5: cmp rdx, rax
    *(bytes<0>*)<sym> = t480;

    // 0x180bd48ab: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5249;

    // 0x180bd48b6: mov r14d, esi
    *(bytes<0>*)<sym> = t481;

    // 0x180bd48b9: mov dword ptr [rbp - 0x34], esi
    *(uint8_t*)0x7fff001fedfc = t482;
    *(uint32_t*)0x7fff001fedfc = t481;

    // 0x180bd4922: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5382;

    // 0x180bd4937: cmp rsi, rcx
    *(bytes<0>*)<sym> = t483;

    // 0x180bd493e: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t484;
    *(uint8_t*)0x7fff001fee2d = t484;

    // 0x180bd497b: cmp r12, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x180bd4982: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t486;
    *(uint8_t*)0x7fff001fee2e = t486;

    // 0x180bd49bf: cmp r12, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x180bd49c5: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t488;
    *(uint8_t*)0x7fff001fee2f = t488;

    // 0x180bd4a2c: mov ecx, r13d
    *(bytes<0>*)<sym> = t489;

    // 0x180bd4a34: movzx ecx, cl
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x180bd4a41: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5732;

    // 0x180bd4a4b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5756;

    // 0x180bd4a8b: mov qword ptr [r11], rsi
    *(uint64_t*)0x7fff001fee40 = v5764;

    // 0x180bd4a8e: mov qword ptr [r11 + 8], rax
    *(uint64_t*)0x7fff001fee48 = v5837;

    // 0x180bd4ac7: mov qword ptr [r11 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t492;
    *(uint8_t*)0x7fff001fee7e = t493;
    *(uint8_t*)0x7fff001fee7d = t494;
    *(uint8_t*)0x7fff001fee7c = t495;
    *(uint8_t*)0x7fff001fee7b = t496;
    *(uint8_t*)0x7fff001fee7a = t497;
    *(uint8_t*)0x7fff001fee79 = t498;
    *(uint64_t*)0x7fff001fee78 = v5942;

    // 0x180bd4b15: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd4b33: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bd4b72: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t499;
    *(uint8_t*)0x7fff001feebe = t500;
    *(uint8_t*)0x7fff001feebd = t501;
    *(uint8_t*)0x7fff001feebc = t502;
    *(uint8_t*)0x7fff001feebb = t503;
    *(uint8_t*)0x7fff001feeba = t504;
    *(uint8_t*)0x7fff001feeb9 = t505;
    *(uint64_t*)0x7fff001feeb8 = v6173;

    // 0x180bd4bcf: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t506;
    *(uint8_t*)0x7fff001feec6 = t507;
    *(uint8_t*)0x7fff001feec5 = t508;
    *(uint8_t*)0x7fff001feec4 = t509;
    *(uint8_t*)0x7fff001feec3 = t510;
    *(uint8_t*)0x7fff001feec2 = t511;
    *(uint8_t*)0x7fff001feec1 = t512;
    *(uint64_t*)0x7fff001feec0 = v6288;

    // 0x180bd4be7: mov qword ptr [r11 + 0xb8], rdx
    *(uint64_t*)0x7fff001feef8 = v6321;

    // 0x180bd4c1b: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t513;
    *(uint8_t*)0x7fff001fef0e = t514;
    *(uint8_t*)0x7fff001fef0d = t515;
    *(uint8_t*)0x7fff001fef0c = t516;
    *(uint8_t*)0x7fff001fef0b = t517;
    *(uint8_t*)0x7fff001fef0a = t518;
    *(uint8_t*)0x7fff001fef09 = t519;
    *(uint64_t*)0x7fff001fef08 = v6385;

    // 0x180bd4c63: mov qword ptr [r11 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v6478;

    // 0x180bd4ca7: mov qword ptr [r11 + 0xf8], r8
    *(uint64_t*)0x7fff001fef38 = v6574;

    // 0x180bd4cc2: mov qword ptr [r11 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v6609;

    // 0x180bd4cf5: mov ecx, eax
    *(bytes<0>*)<sym> = t520;

    // 0x180bd4d11: movzx ecx, cl
    *(bytes<0>*)<sym> = t521;
    *(bytes<0>*)<sym> = t522;

    // 0x180bd4d19: mov eax, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t481;

    // 0x180bd4d43: mov qword ptr [r11 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v6774;

    // 0x180bd4d4a: mov qword ptr [r11 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v6782;

    // 0x180bd4d95: mov qword ptr [r11 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v6862;

    // 0x180bd4de4: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6951;

    // 0x180bd4e05: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6981;

    // 0x180bd4e21: mov qword ptr [r11 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7012;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v7189;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t523;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v2633;
    *(uint8_t*)0x7fff001ff0a6 = v2634;
    *(uint8_t*)0x7fff001ff0a5 = v2635;
    *(uint8_t*)0x7fff001ff0a4 = v2636;
    *(uint8_t*)0x7fff001ff0a3 = v2637;
    *(uint8_t*)0x7fff001ff0a2 = v2638;
    *(uint8_t*)0x7fff001ff0a1 = v2639;
    *(uint8_t*)0x7fff001ff0a0 = v2640;
    *(uint8_t*)0x7fff001ff09f = v6867;
    *(uint8_t*)0x7fff001ff09e = v6868;
    *(uint8_t*)0x7fff001ff09d = v6869;
    *(uint8_t*)0x7fff001ff09c = v6870;
    *(uint8_t*)0x7fff001ff09b = v6871;
    *(uint8_t*)0x7fff001ff09a = v6872;
    *(uint8_t*)0x7fff001ff099 = v6873;
    *(uint128_t*)0x7fff001ff098 = v7275;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t524;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v2554;
    *(uint8_t*)0x7fff001ff066 = v2555;
    *(uint8_t*)0x7fff001ff065 = v2556;
    *(uint8_t*)0x7fff001ff064 = v2557;
    *(uint8_t*)0x7fff001ff063 = v2558;
    *(uint8_t*)0x7fff001ff062 = v2559;
    *(uint8_t*)0x7fff001ff061 = v2560;
    *(uint8_t*)0x7fff001ff060 = v2561;
    *(uint8_t*)0x7fff001ff05f = v2535;
    *(uint8_t*)0x7fff001ff05e = v2536;
    *(uint8_t*)0x7fff001ff05d = v2537;
    *(uint8_t*)0x7fff001ff05c = v2538;
    *(uint8_t*)0x7fff001ff05b = v2539;
    *(uint8_t*)0x7fff001ff05a = v2540;
    *(uint8_t*)0x7fff001ff059 = v2541;
    *(uint128_t*)0x7fff001ff058 = v7396;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t525;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v6394;
    *(uint8_t*)0x7fff001feff6 = v6395;
    *(uint8_t*)0x7fff001feff5 = v6396;
    *(uint8_t*)0x7fff001feff4 = v6397;
    *(uint8_t*)0x7fff001feff3 = v6398;
    *(uint8_t*)0x7fff001feff2 = v6399;
    *(uint8_t*)0x7fff001feff1 = v6400;
    *(uint8_t*)0x7fff001feff0 = v6401;
    *(uint8_t*)0x7fff001fefef = v2401;
    *(uint8_t*)0x7fff001fefee = v2402;
    *(uint8_t*)0x7fff001fefed = v2403;
    *(uint8_t*)0x7fff001fefec = v2404;
    *(uint8_t*)0x7fff001fefeb = v2405;
    *(uint8_t*)0x7fff001fefea = v2406;
    *(uint8_t*)0x7fff001fefe9 = v2407;
    *(uint128_t*)0x7fff001fefe8 = v7607;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t526;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2365;
    *(uint8_t*)0x7fff001fefd6 = v2366;
    *(uint8_t*)0x7fff001fefd5 = v2367;
    *(uint8_t*)0x7fff001fefd4 = v2368;
    *(uint8_t*)0x7fff001fefd3 = v2369;
    *(uint8_t*)0x7fff001fefd2 = v2370;
    *(uint8_t*)0x7fff001fefd1 = v2371;
    *(uint8_t*)0x7fff001fefcf = v2346;
    *(uint8_t*)0x7fff001fefce = v2347;
    *(uint8_t*)0x7fff001fefcd = v2348;
    *(uint8_t*)0x7fff001fefcc = v2349;
    *(uint8_t*)0x7fff001fefcb = v2350;
    *(uint8_t*)0x7fff001fefca = v2351;
    *(uint8_t*)0x7fff001fefc9 = v2352;
    *(uint128_t*)0x7fff001fefc8 = v7668;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t527;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2316;
    *(uint8_t*)0x7fff001fefb6 = v2317;
    *(uint8_t*)0x7fff001fefb5 = v2318;
    *(uint8_t*)0x7fff001fefb4 = v2319;
    *(uint8_t*)0x7fff001fefb3 = v2320;
    *(uint8_t*)0x7fff001fefb2 = v2321;
    *(uint8_t*)0x7fff001fefb1 = v2322;
    *(uint8_t*)0x7fff001fefaf = v6297;
    *(uint8_t*)0x7fff001fefae = v6298;
    *(uint8_t*)0x7fff001fefad = v6299;
    *(uint8_t*)0x7fff001fefac = v6300;
    *(uint8_t*)0x7fff001fefab = v6301;
    *(uint8_t*)0x7fff001fefaa = v6302;
    *(uint8_t*)0x7fff001fefa9 = v6303;
    *(uint128_t*)0x7fff001fefa8 = v7729;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t528;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v6182;
    *(uint8_t*)0x7fff001fefa6 = v6183;
    *(uint8_t*)0x7fff001fefa5 = v6184;
    *(uint8_t*)0x7fff001fefa4 = v6185;
    *(uint8_t*)0x7fff001fefa3 = v6186;
    *(uint8_t*)0x7fff001fefa2 = v6187;
    *(uint8_t*)0x7fff001fefa1 = v6188;
    *(uint8_t*)0x7fff001fef9f = v2275;
    *(uint8_t*)0x7fff001fef9e = v2276;
    *(uint8_t*)0x7fff001fef9d = v2277;
    *(uint8_t*)0x7fff001fef9c = v2278;
    *(uint8_t*)0x7fff001fef9b = v2279;
    *(uint8_t*)0x7fff001fef9a = v2280;
    *(uint8_t*)0x7fff001fef99 = v2281;
    *(uint128_t*)0x7fff001fef98 = v7760;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0xff;
    *(uint8_t*)0x7fff001fef79 = 0xb6;
    *(uint128_t*)0x7fff001fef78 = 0x17fffb669;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t529;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v5951;
    *(uint8_t*)0x7fff001fef66 = v5952;
    *(uint8_t*)0x7fff001fef65 = v5953;
    *(uint8_t*)0x7fff001fef64 = v5954;
    *(uint8_t*)0x7fff001fef63 = v5955;
    *(uint8_t*)0x7fff001fef62 = v5956;
    *(uint8_t*)0x7fff001fef61 = v5957;
    *(uint8_t*)0x7fff001fef5f = v2146;
    *(uint8_t*)0x7fff001fef5e = v2147;
    *(uint8_t*)0x7fff001fef5d = v2148;
    *(uint8_t*)0x7fff001fef5c = v2149;
    *(uint8_t*)0x7fff001fef5b = v2150;
    *(uint8_t*)0x7fff001fef5a = v2151;
    *(uint8_t*)0x7fff001fef59 = v2152;
    *(uint128_t*)0x7fff001fef58 = v7881;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x2;
    *(uint128_t*)0x7fff001fef28 = 0xbd4ef4151f816cac;

    // 0x18016fa8a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef28 = v8026;

    // 0x18016fa9b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0cf = 0x15;
    *(uint8_t*)0x7fff001ff0ce = 0xaa;
    *(uint8_t*)0x7fff001ff0cd = 0x78;
    *(uint8_t*)0x7fff001ff0cc = 0xb2;
    *(uint8_t*)0x7fff001ff0cb = 0x4;
    *(uint8_t*)0x7fff001ff0ca = 0x7f;
    *(uint8_t*)0x7fff001ff0c9 = 0x4f;
    *(uint64_t*)0x7fff001ff0c8 = v8047;

    // 0x18178af88: push rbp
    *(uint8_t*)0x7fff001fef17 = t530;
    *(uint8_t*)0x7fff001fef16 = t531;
    *(uint8_t*)0x7fff001fef15 = t532;
    *(uint8_t*)0x7fff001fef14 = t533;
    *(uint8_t*)0x7fff001fef13 = t534;
    *(uint8_t*)0x7fff001fef12 = t535;
    *(uint8_t*)0x7fff001fef11 = t536;
    *(uint64_t*)0x7fff001fef10 = v7185;

    // 0x18178afe3: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3dcc1a6c4a44c232;

    // 0x18178aff7: cmp r12, rax
    *(bytes<0>*)<sym> = 0x841fa6637cf234c0;

    // 0x18178affe: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v8193;

    // 0x18178b00f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x841fa6637cf234bf;

    // 0x18178b016: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8223;

    // 0x18178b03a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001feed8 = v8267;

    // 0x18178b062: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001fed87 = 0x6e;
    *(uint8_t*)0x7fff001fed86 = 0xa5;
    *(uint8_t*)0x7fff001fed85 = 0x3a;
    *(uint8_t*)0x7fff001fed84 = 0xca;
    *(uint8_t*)0x7fff001fed83 = 0x96;
    *(uint8_t*)0x7fff001fed82 = 0xea;
    *(uint8_t*)0x7fff001fed81 = 0xae;
    *(uint64_t*)0x7fff001fed80 = v8307;

    // 0x18178b073: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8328;

    // 0x18178b0aa: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fee78 = v8392;

    // 0x18178b0db: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001fee80 = v8452;

    // 0x18178b10c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fee97 = 0xb4;
    *(uint8_t*)0x7fff001fee96 = 0xd;
    *(uint8_t*)0x7fff001fee95 = 0x48;
    *(uint8_t*)0x7fff001fee94 = 0xa9;
    *(uint8_t*)0x7fff001fee93 = 0x39;
    *(uint8_t*)0x7fff001fee92 = 0x5e;
    *(uint8_t*)0x7fff001fee91 = 0x2c;
    *(uint64_t*)0x7fff001fee90 = v8512;

    // 0x18178b11d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fee9f = 0xff;
    *(uint8_t*)0x7fff001fee9e = 0xff;
    *(uint8_t*)0x7fff001fee9d = 0xff;
    *(uint8_t*)0x7fff001fee9c = 0xff;
    *(uint64_t*)0x7fff001fee98 = v8356;

    // 0x18178b138: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001fee88 = v8247;

    // 0x18178b145: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fef00 = v8594;

    // 0x18178b173: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xf0;
    *(uint64_t*)0x7fff001fee50 = v8382;

    // 0x18178b17d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001feeb0 = v8667;

    // 0x18178b188: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8686;

    // 0x18178b19f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001feee0 = v8713;

    // 0x18178b1b4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001feef8 = v8742;

    // 0x18178b1c4: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xa1075620fbfac7ed;

    // 0x18178b1ca: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v8774;

    // 0x18178b1dd: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xa1075620fbfac7ee;

    // 0x18178b1e3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v8804;

    // 0x18178b214: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xee;
    *(uint64_t*)0x7fff001feee8 = v8840;

    // 0x18178b228: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001feef0 = v8728;

    // 0x18178b23e: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001feeb8 = v8912;

    // 0x18178b249: cmp rcx, r11
    *(bytes<0>*)<sym> = v8903;

    // 0x18178b260: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001feea8 = v8983;

    // 0x18178b26b: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8998;

    // 0x18178b27c: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9019;

    // 0x18178b289: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fee27 = 0xcf;
    *(uint8_t*)0x7fff001fee26 = 0xc8;
    *(uint8_t*)0x7fff001fee25 = 0x82;
    *(uint8_t*)0x7fff001fee24 = 0x43;
    *(uint8_t*)0x7fff001fee23 = 0x5f;
    *(uint8_t*)0x7fff001fee22 = 0xdc;
    *(uint8_t*)0x7fff001fee21 = 0x7d;
    *(uint64_t*)0x7fff001fee20 = v9040;

    // 0x18178b293: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xef;
    *(uint64_t*)0x7fff001fedd0 = v8108;

    // 0x18178b29e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001feea7 = t537;
    *(uint8_t*)0x7fff001feea6 = t538;
    *(uint8_t*)0x7fff001feea5 = t539;
    *(uint8_t*)0x7fff001feea4 = t540;
    *(uint8_t*)0x7fff001feea3 = t541;
    *(uint8_t*)0x7fff001feea2 = t542;
    *(uint8_t*)0x7fff001feea1 = t543;
    *(uint64_t*)0x7fff001feea0 = v9066;

    // 0x18178b2a6: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v9079;

    // 0x18178b2b1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fee3f = t544;
    *(uint8_t*)0x7fff001fee3e = t545;
    *(uint8_t*)0x7fff001fee3d = t546;
    *(uint8_t*)0x7fff001fee3c = t547;
    *(uint8_t*)0x7fff001fee3b = t548;
    *(uint8_t*)0x7fff001fee3a = t549;
    *(uint8_t*)0x7fff001fee39 = t550;
    *(uint64_t*)0x7fff001fee38 = v9092;

    // 0x18178b2bf: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fee6f = t551;
    *(uint8_t*)0x7fff001fee6e = t552;
    *(uint8_t*)0x7fff001fee6d = t553;
    *(uint8_t*)0x7fff001fee6c = t554;
    *(uint8_t*)0x7fff001fee6b = t555;
    *(uint8_t*)0x7fff001fee6a = t556;
    *(uint8_t*)0x7fff001fee69 = t557;
    *(uint64_t*)0x7fff001fee68 = v9105;

    // 0x18178b2cd: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fedcf = t558;
    *(uint8_t*)0x7fff001fedce = t559;
    *(uint8_t*)0x7fff001fedcd = t560;
    *(uint8_t*)0x7fff001fedcc = t561;
    *(uint8_t*)0x7fff001fedcb = t562;
    *(uint8_t*)0x7fff001fedca = t563;
    *(uint8_t*)0x7fff001fedc9 = t564;
    *(uint64_t*)0x7fff001fedc8 = v9118;

    // 0x18178b2e9: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9135;

    // 0x18178b2f7: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v9148;

    // 0x18178b305: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9161;

    // 0x18178b316: mov qword ptr [r9 + r14], rcx
    *(uint8_t*)0x7fff001fee17 = t558;
    *(uint8_t*)0x7fff001fee16 = t559;
    *(uint8_t*)0x7fff001fee15 = t560;
    *(uint8_t*)0x7fff001fee14 = t561;
    *(uint8_t*)0x7fff001fee13 = t562;
    *(uint8_t*)0x7fff001fee12 = t563;
    *(uint8_t*)0x7fff001fee11 = t564;
    *(uint64_t*)0x7fff001fee10 = v9118;

    // 0x18178b32f: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fedb7 = 0x6e;
    *(uint8_t*)0x7fff001fedb6 = 0xc6;
    *(uint8_t*)0x7fff001fedb5 = 0xc5;
    *(uint8_t*)0x7fff001fedb4 = 0x7f;
    *(uint8_t*)0x7fff001fedb3 = 0xea;
    *(uint8_t*)0x7fff001fedb2 = 0x94;
    *(uint8_t*)0x7fff001fedb1 = 0x89;
    *(uint64_t*)0x7fff001fedb0 = v9197;

    // 0x18178b385: mov qword ptr [r14 + rdx], rbx
    *(uint64_t*)0x7fff001fee10 = v9131;

    // 0x18178b391: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8709;

    // 0x18178b3a7: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fed97 = 0x91;
    *(uint8_t*)0x7fff001fed96 = 0x5a;
    *(uint8_t*)0x7fff001fed95 = 0xc5;
    *(uint8_t*)0x7fff001fed94 = 0x35;
    *(uint8_t*)0x7fff001fed93 = 0x69;
    *(uint8_t*)0x7fff001fed92 = 0x15;
    *(uint8_t*)0x7fff001fed91 = 0x51;
    *(uint64_t*)0x7fff001fed90 = v9316;

    // 0x18178b3b2: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fee7f = 0xff;
    *(uint8_t*)0x7fff001fee7e = 0xff;
    *(uint8_t*)0x7fff001fee7d = 0xff;
    *(uint8_t*)0x7fff001fee7c = 0xff;
    *(uint8_t*)0x7fff001fee7b = 0xff;
    *(uint8_t*)0x7fff001fee7a = 0xff;
    *(uint8_t*)0x7fff001fee79 = 0xff;
    *(uint64_t*)0x7fff001fee78 = v9335;

    // 0x18178b3d0: mov qword ptr [rdx + rcx], rdi
    *(uint64_t*)0x7fff001fee10 = v9133;

    // 0x18178b3d7: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001feecf = 0x91;
    *(uint8_t*)0x7fff001feece = 0x5a;
    *(uint8_t*)0x7fff001feecd = 0xc5;
    *(uint8_t*)0x7fff001feecc = 0x35;
    *(uint8_t*)0x7fff001feecb = 0x69;
    *(uint8_t*)0x7fff001feeca = 0x15;
    *(uint8_t*)0x7fff001feec9 = 0x51;
    *(uint64_t*)0x7fff001feec8 = v9385;

    // 0x18178b3de: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fede7 = 0xff;
    *(uint8_t*)0x7fff001fede6 = 0xff;
    *(uint8_t*)0x7fff001fede5 = 0xff;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0xff;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xff;
    *(uint64_t*)0x7fff001fede0 = v9404;

    // 0x18178b42e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001feec7 = 0x59;
    *(uint8_t*)0x7fff001feec6 = 0x13;
    *(uint8_t*)0x7fff001feec5 = 0x59;
    *(uint8_t*)0x7fff001feec4 = 0xa3;
    *(uint8_t*)0x7fff001feec3 = 0x36;
    *(uint8_t*)0x7fff001feec2 = 0x8f;
    *(uint8_t*)0x7fff001feec1 = 0xce;
    *(uint64_t*)0x7fff001feec0 = v9471;

    // 0x18178b4a5: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001fee87 = 0x51;
    *(uint8_t*)0x7fff001fee86 = 0xb8;
    *(uint8_t*)0x7fff001fee85 = 0xcf;
    *(uint8_t*)0x7fff001fee84 = 0x64;
    *(uint8_t*)0x7fff001fee83 = 0xbc;
    *(uint8_t*)0x7fff001fee82 = 0x2d;
    *(uint8_t*)0x7fff001fee81 = 0x13;
    *(uint64_t*)0x7fff001fee80 = v9580;

    // 0x18178b4f8: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fedef = 0x91;
    *(uint8_t*)0x7fff001fedee = 0xa3;
    *(uint8_t*)0x7fff001feded = 0xc3;
    *(uint8_t*)0x7fff001fedec = 0x4b;
    *(uint8_t*)0x7fff001fedeb = 0xa8;
    *(uint8_t*)0x7fff001fedea = 0xd4;
    *(uint8_t*)0x7fff001fede9 = 0x49;
    *(uint64_t*)0x7fff001fede8 = v9686;

    // 0x18178b5bd: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fedff = 0xf8;
    *(uint8_t*)0x7fff001fedfe = 0xac;
    *(uint8_t*)0x7fff001fedfd = 0x21;
    *(uint8_t*)0x7fff001fedfc = 0x85;
    *(uint8_t*)0x7fff001fedfb = 0xc4;
    *(uint8_t*)0x7fff001fedfa = 0x81;
    *(uint8_t*)0x7fff001fedf9 = 0x6b;
    *(uint64_t*)0x7fff001fedf8 = v9918;

    // 0x18178b5cf: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v9939;

    // 0x18178b5dd: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9966;

    // 0x18178b625: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x791b5f65259568fa;

    // 0x18178b696: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fee4f = 0x15;
    *(uint8_t*)0x7fff001fee4e = 0xaa;
    *(uint8_t*)0x7fff001fee4d = 0x78;
    *(uint8_t*)0x7fff001fee4c = 0xb2;
    *(uint8_t*)0x7fff001fee4b = 0x4;
    *(uint8_t*)0x7fff001fee4a = 0x7f;
    *(uint8_t*)0x7fff001fee49 = 0x4f;
    *(uint64_t*)0x7fff001fee48 = v8112;

    // 0x18178b6a9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v10206;

    // 0x18178b6d4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1438eef446360a54;

    // 0x18178b6de: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v10270;

    // 0x18178b722: mov qword ptr [rcx + r12], r11
    *(uint64_t*)0x7fff001fee10 = v10329;

    // 0x18178b73a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa8d55cef4c13ef52;

    // 0x18178b77c: mov qword ptr [rcx + r12], r13
    *(uint64_t*)0x7fff001fee10 = v10420;

    // 0x18178b79f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2c8bf52a899aa84f;

    // 0x18178b7a9: mov dword ptr [rbp - 0x78], edi
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint32_t*)0x7fff001fee98 = 0x0;

    // 0x18178b7f8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v10583;

    // 0x18178b87b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10740;

    // 0x18178b893: cmp rdi, rcx
    *(bytes<0>*)<sym> = t565;

    // 0x18178b89a: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fef0c = t566;
    *(uint8_t*)0x7fff001fef0c = t566;

    // 0x18178b8db: mov qword ptr [rcx + r10], r8
    *(uint64_t*)0x7fff001fee10 = v10824;

    // 0x18178b8f3: cmp rdi, rcx
    *(bytes<0>*)<sym> = t567;

    // 0x18178b8fa: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fef0d = t568;
    *(uint8_t*)0x7fff001fef0d = t568;

    // 0x18178b935: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10919;

    // 0x18178b940: mov dword ptr [rbx + r10], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18178b958: cmp rdi, rcx
    *(bytes<0>*)<sym> = t569;

    // 0x18178b95e: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fef0e = t570;
    *(uint8_t*)0x7fff001fef0e = t570;

    // 0x18178b990: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001feeb7 = t571;
    *(uint8_t*)0x7fff001feeb6 = t572;
    *(uint8_t*)0x7fff001feeb5 = t573;
    *(uint8_t*)0x7fff001feeb4 = t574;
    *(uint8_t*)0x7fff001feeb3 = t575;
    *(uint8_t*)0x7fff001feeb2 = t576;
    *(uint8_t*)0x7fff001feeb1 = t577;
    *(uint64_t*)0x7fff001feeb0 = v11026;

    // 0x18178ba02: mov ecx, r8d
    *(bytes<0>*)<sym> = t578;

    // 0x18178ba0a: movzx ecx, cl
    *(bytes<0>*)<sym> = t579;
    *(bytes<0>*)<sym> = t580;

    // 0x18178ba10: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v11195;

    // 0x18178ba24: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fef0f = 0xf0;

    // 0x18178ba48: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v11261;

    // 0x18178ba5d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x5225100b53bed37c;

    // 0x18178baac: movups xmmword ptr [rcx + r8], xmm1
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0xff;
    *(uint128_t*)0x7fff001fee10 = 0xffffffffffffffff915ac535691551f0;

    // 0x18178bac5: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa2605beb3ce524b2;

    // 0x18178bb0a: mov qword ptr [rcx + r13], rbx
    *(uint64_t*)0x7fff001fee10 = v11450;

    // 0x18178bb23: mov qword ptr [r13 + rbx], rcx
    *(uint8_t*)0x7fff001fee17 = 0x91;
    *(uint8_t*)0x7fff001fee16 = 0xa3;
    *(uint8_t*)0x7fff001fee15 = 0xc3;
    *(uint8_t*)0x7fff001fee14 = 0x4b;
    *(uint8_t*)0x7fff001fee13 = 0xa8;
    *(uint8_t*)0x7fff001fee12 = 0xd4;
    *(uint8_t*)0x7fff001fee11 = 0x49;
    *(uint64_t*)0x7fff001fee10 = v11465;

    // 0x18178bb3c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe3f477ce5faeaa82;

    // 0x18178bbb9: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v11656;

    // 0x18178bbc3: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001feeaf = 0xf4;
    *(uint8_t*)0x7fff001feeae = 0x45;
    *(uint8_t*)0x7fff001feead = 0xa2;
    *(uint8_t*)0x7fff001feeac = 0x99;
    *(uint8_t*)0x7fff001feeab = 0xb3;
    *(uint8_t*)0x7fff001feeaa = 0x52;
    *(uint8_t*)0x7fff001feea9 = 0x6e;
    *(uint64_t*)0x7fff001feea8 = v11678;

    // 0x18178bbd0: mov ecx, r10d
    *(bytes<0>*)<sym> = t581;

    // 0x18178bbd3: and ecx, edx
    *(bytes<0>*)<sym> = t582;

    // 0x18178bbd5: add ecx, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x18178bc0c: and r8d, edx
    *(bytes<0>*)<sym> = t584;

    // 0x18178bc13: mov edx, r10d
    *(bytes<0>*)<sym> = t585;

    // 0x18178bc16: and edx, 1
    *(bytes<0>*)<sym> = t586;

    // 0x18178bc19: lea edx, [rdx + r8*2]
    *(bytes<0>*)<sym> = t587;

    // 0x18178bc1d: and r10d, 0x1e00000
    *(bytes<0>*)<sym> = t588;

    // 0x18178bc24: or r10d, edx
    *(bytes<0>*)<sym> = t589;

    // 0x18178bc41: cmp rdi, rcx
    *(bytes<0>*)<sym> = t590;

    // 0x18178bc44: adc r10d, 0
    *(bytes<0>*)<sym> = t591;

    // 0x18178bc4b: and ecx, r9d
    *(bytes<0>*)<sym> = t592;

    // 0x18178bc4e: cmp rsi, r8
    *(bytes<0>*)<sym> = t593;

    // 0x18178bc51: adc r10d, r9d
    *(bytes<0>*)<sym> = t594;

    // 0x18178bc57: cmp rsi, rax
    *(bytes<0>*)<sym> = t595;

    // 0x18178bc5a: sbb r10d, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x18178bc6d: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v11931;

    // 0x18178bca1: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fef2f = 0xf4;
    *(uint8_t*)0x7fff001fef2e = 0x45;
    *(uint8_t*)0x7fff001fef2d = 0xa2;
    *(uint8_t*)0x7fff001fef2c = 0x99;
    *(uint8_t*)0x7fff001fef2b = 0xb3;
    *(uint8_t*)0x7fff001fef2a = 0x52;
    *(uint8_t*)0x7fff001fef29 = 0x6e;
    *(uint64_t*)0x7fff001fef28 = v11686;

    // 0x18178bca5: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fef37 = t597;
    *(uint8_t*)0x7fff001fef36 = t598;
    *(uint8_t*)0x7fff001fef35 = t599;
    *(uint8_t*)0x7fff001fef34 = t600;
    *(uint8_t*)0x7fff001fef33 = t601;
    *(uint8_t*)0x7fff001fef32 = t602;
    *(uint8_t*)0x7fff001fef31 = t603;
    *(uint64_t*)0x7fff001fef30 = v11997;

    // 0x18178bd0b: and r15d, 0x78e38d
    *(bytes<0>*)<sym> = t604;

    // 0x18178bd12: cmp r9, rax
    *(bytes<0>*)<sym> = t605;

    // 0x18178bd15: adc r11d, 0
    *(bytes<0>*)<sym> = t606;

    // 0x18178bd1c: cmp r9, rsi
    *(bytes<0>*)<sym> = t607;

    // 0x18178bd1f: sbb r11d, r15d
    *(bytes<0>*)<sym> = t608;

    // 0x18178bd22: add r11d, 0xffbc71c6
    *(bytes<0>*)<sym> = t609;

    // 0x18178bd92: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001fefa7 = t610;
    *(uint8_t*)0x7fff001fefa6 = t611;
    *(uint8_t*)0x7fff001fefa5 = t612;
    *(uint8_t*)0x7fff001fefa4 = t613;
    *(uint8_t*)0x7fff001fefa3 = t614;
    *(uint8_t*)0x7fff001fefa2 = t615;
    *(uint8_t*)0x7fff001fefa1 = t616;
    *(uint64_t*)0x7fff001fefa0 = v12336;

    // 0x18178bdd8: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001feef7 = 0x8b;
    *(uint8_t*)0x7fff001feef6 = 0xdd;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0xe5;
    *(uint8_t*)0x7fff001feef3 = 0x5f;
    *(uint8_t*)0x7fff001feef2 = 0x8b;
    *(uint8_t*)0x7fff001feef1 = 0xde;
    *(uint64_t*)0x7fff001feef0 = v12397;

    // 0x18178be42: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001fefaf = t617;
    *(uint8_t*)0x7fff001fefae = t618;
    *(uint8_t*)0x7fff001fefad = t619;
    *(uint8_t*)0x7fff001fefac = t620;
    *(uint8_t*)0x7fff001fefab = t621;
    *(uint8_t*)0x7fff001fefaa = t622;
    *(uint8_t*)0x7fff001fefa9 = t623;
    *(uint64_t*)0x7fff001fefa8 = v12550;

    // 0x18178be73: mov qword ptr [r12 + 0xa0], r9
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v12615;

    // 0x18178bec4: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v12716;

    // 0x18178bf4f: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v12830;

    // 0x18178bf7a: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v12935;

    // 0x18178bf82: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v12927;

    // 0x18178c013: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint64_t*)0x7fff001ff098 = v13115;

    // 0x18178c024: mov ecx, eax
    *(bytes<0>*)<sym> = t624;

    // 0x18178c02d: movzx esi, cl
    *(bytes<0>*)<sym> = t625;
    *(bytes<0>*)<sym> = t626;

    // 0x18178c084: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v13256;

    // 0x18178c08c: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint64_t*)0x7fff001ff0b0 = v13264;

    // 0x18178c0a9: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff0c7 = t627;
    *(uint8_t*)0x7fff001ff0c6 = t628;
    *(uint8_t*)0x7fff001ff0c5 = t629;
    *(uint8_t*)0x7fff001ff0c4 = t630;
    *(uint8_t*)0x7fff001ff0c3 = t631;
    *(uint8_t*)0x7fff001ff0c2 = t632;
    *(uint8_t*)0x7fff001ff0c1 = t633;
    *(uint64_t*)0x7fff001ff0c0 = v13304;

    // 0x1803dca23: call 0x180390039
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x80;
    *(uint8_t*)0x7fff001fef22 = 0x3d;
    *(uint8_t*)0x7fff001fef21 = 0xca;
    *(uint64_t*)0x7fff001fef20 = 0x1803dca28;
```
